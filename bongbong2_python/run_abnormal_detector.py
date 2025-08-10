import cv2
from ultralytics import YOLO
from datetime import datetime
from pathlib import Path
import asyncio
from typing import List
import os
from devices import get_all_devices
from alarms import get_alarms
import ollama
import json
from datetime import datetime
from pytz import timezone
import user_info
import requests
from notifications import add_notifications, get_notifications

# YOLO 모델 로드 (CUDA)
model = YOLO("yolov8n.pt").to("cuda")

# 저장 폴더 생성
save_dir = 'detections'
Path(save_dir).mkdir(exist_ok=True)

# Ollama 모델 리스트 (예: 3개)
OLLAMA_MODELS = ["openbmb/minicpm-o2.6:8b", "qwen2.5vl:7b", "llava:7b"]
OLLAMA_SERVER = "http://localhost:11434"

# Ollama LLM 호출 함수
def call_ollama(model: str, prompt: str) -> str:
    response = ollama.chat(model=model, messages=[{"role": "user", "content": prompt}])
    return response["message"]["content"]

# LLM에 보낼 프롬프트 생성
def make_prompt(image_path: str, alarms: list) -> str:
    alarm_lines = []
    alarm_names = []
    for a in alarms:
        alarm_lines.append(f'"{a["name"]}": "{a["description"]}".')
        alarm_lines.append(f'The sensitivity for detecting "{a["name"]}" is {a.get("sensitivity", "unknown")/100.0}.')
        alarm_names.append(a["name"])

    alarm_text = "\n".join(alarm_lines)

    # Alarm 이름들을 ", "로 연결하고 마지막은 "and" 붙이기
    if len(alarm_names) > 1:
        alarm_list_str = "\""+"\", \"".join(alarm_names)+"\""
    elif alarm_names:
        alarm_list_str = alarm_names[0]
    else:
        alarm_list_str = ""

    prompt = (
        f"{image_path} Now, we will classify this image\n"
        f"{alarm_text}\n"
        f"Find my pet from the given picture and recognize if his status is one of {alarm_list_str} or Normal.\n"
        f"Answer only with one of: \"{alarm_list_str}\" and Normal"
    )
    return prompt


def send_slack_alert(notification:dict, user_key):    

    slack_url = user_info.get_slack_url(user_key)

    try:

        print(user_key, slack_url, notification)

        message = {
            "text": f'{notification['reason']} 으로 인한 알람 발생, 대시보드 확인요망'
        }

        response = requests.post(
            slack_url, data=json.dumps(message),
            headers={'Content-Type': 'application/json'}
        )

        if response.status_code == 200:
            print("Notification sent successfully!")
        else:
            print(f"Failed to send notification: {response.status_code}, {response.text}")
    except:
        print(f"Failed to send notification")

async def process_devices():
    while True:
        disappeared = True
        final_status = 'Normal'
        devices = get_all_devices()
        for device in devices:
            alarms = get_alarms(device['user_key'])

            print(f"Processing device {device['id']}...")
            cap = cv2.VideoCapture(device["url"])
            success, frame = cap.read()
            cap.release()

            if not success:
                print(f"[WARN] Cannot read from {device['url']}")
                continue

            h, w, _ = frame.shape

            # ROI 좌표 계산
            x1 = int(device["roi"]['left']/100.0 * w)
            y1 = int(device["roi"]['top']/100.0 * h)
            x2 = int(device["roi"]['right']/100.0 * w)
            y2 = int(device["roi"]['bottom']/100.0 * h)

            roi_frame = frame[y1:y2, x1:x2]

            # YOLO 탐지
            results = model.predict(roi_frame, verbose=False)

            detected_dog = False
            for box in results[0].boxes:
                cls = int(box.cls[0])
                label = model.names[cls]
                if label.lower() == "dog":
                    detected_dog = True
                    break

            if detected_dog:
                disappeared = False
                os.makedirs(os.path.join(save_dir, str(device['id'])), exist_ok=True)
                filename = os.path.join(save_dir, str(device['id']), f'device_{device['id']}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.jpg')
                cv2.imwrite(filename, roi_frame)
                print(f"[INFO] Dog detected! Saved {filename}")

                # LLM에 질의할 프롬프트 생성
                prompt = make_prompt(filename, alarms)
                print(f"[prompt] {prompt}")

                llm_results = []

                # Ollama 모델 3개에 질의
                for m in OLLAMA_MODELS:
                    llm_result = call_ollama(m, prompt)
                    llm_results.append(llm_result)
                    print(f"Model {m} response: {llm_result.strip()}")

                # 응답 중 가장 많이 나온 상태 출력
                counts = {'Normal': 0}
                for alarm in alarms:
                    counts[alarm["name"]] = 0
                for r in llm_results:
                    r_clean = str(r.strip())
                    abnormal_detected = False
                    for count in counts.keys():
                        if count.lower() in r_clean.lower():
                            counts[count] += 1
                            abnormal_detected = True
                    if abnormal_detected == False:
                        counts['Normal'] += 1

                final_status = max(counts, key=counts.get)
                print(counts)
                print(f"Final detected status: {final_status}")

                if final_status != 'Normal' and counts[final_status] > len(counts.keys())/2:
                    print('Sending notification')
                    notifications = get_notifications(device['user_key'])

                    new_id = max(a["id"] for a in notifications) + 1 if notifications else 1

                    notification = {
                        "id": new_id,
                        "date": datetime.now(timezone('Asia/Seoul')).strftime('%Y-%m-%d %H:%M:%S'),
                        "reason": final_status,
                        "image": filename
                    }

                    notifications.append(notification)

                    add_notifications(device['user_key'], notification)

                    send_slack_alert(notification, device['user_key'])

            else:
                print(f"[INFO] No dog in ROI for device {device['id']}")

        if disappeared:
            final_status = 'Disappeared'
            print(f"Final detected status: {final_status}")

            print('Sending notification')
            notifications = get_notifications(device['user_key'])

            new_id = max(a["id"] for a in notifications) + 1 if notifications else 1

            notification = {
                "id": new_id,
                "date": datetime.now(timezone('Asia/Seoul')).strftime('%Y-%m-%d %H:%M:%S'),
                "reason": final_status,
                "image": filename
            }

            notifications.append(notification)

            add_notifications(device['user_key'], notification)

            send_slack_alert(notification, device['user_key'])
        

if __name__ == "__main__":
    asyncio.run(process_devices())