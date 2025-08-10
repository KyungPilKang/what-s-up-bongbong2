from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import StreamingResponse, JSONResponse
from pydantic import BaseModel
from io import BytesIO
from typing import Dict
from PIL import Image, ImageDraw
from devices import get_devices, add_devices, update_devices, delete_devices
from alarms import get_alarms, add_alarms, update_alarms, delete_alarms
from notifications import get_notifications, delete_notifications
import json
import cv2

app = FastAPI()

class ROI(BaseModel):
    left: int = 0
    top: int = 0
    right: int = 0
    bottom: int = 0


class UserKeyRequest(BaseModel):
    user_key: str = '10000000'


@app.post("/devices")
async def get_all_devices(user_key: UserKeyRequest):

    devices = get_devices(user_key.user_key)

    data = [
        {
            "id": d["id"],
            "name": d["name"],
            "url": d["url"],
            "status": d["status"],
            "roi": d["roi"]
        }
        for d in devices
    ]
    print(data)
    return JSONResponse(content=data, media_type="application/json; charset=utf-8")


@app.get("/devices/image/{device_id}", response_class=StreamingResponse)
async def get_device_image(user_key: str, device_id: int):
    devices = get_devices(user_key)
    device = next((d for d in devices if d["id"] == device_id), None)

    cap = cv2.VideoCapture(device["url"])
    success, frame = cap.read()
    ret, jpeg = cv2.imencode('.jpg', frame)
    cap.release()

    if not device:
        raise HTTPException(status_code=404, detail="Device not found")
    return StreamingResponse(BytesIO(jpeg.tobytes()), media_type="image/jpeg")

@app.post("/notifications")
async def get_notification(user_key: UserKeyRequest):

    notifications = get_notifications(user_key.user_key)

    data = [
        {
            "id": n["id"], 
            "date": n["date"].strftime('%Y-%m-%d %H:%M:%S'), 
            "reason": n["reason"]
        }
        for n in notifications
    ]
    

    return JSONResponse(content=data, media_type="application/json; charset=utf-8")         

@app.get("/notifications/{notification_id}")
async def get_notification_image(user_key: str, notification_id: int):
    notifications = get_notifications(user_key)

    notif = next((n for n in notifications if n["id"] == notification_id), None)
    if not notif:
        raise HTTPException(status_code=404, detail="Notification not found")

    return StreamingResponse(BytesIO(open(notif["image"], "rb").read()), media_type="image/jpeg")

@app.post("/notifications/delete/{notification_id}")
async def delete_notification_image(user_key: UserKeyRequest, notification_id: int):
    notifications = get_notifications(user_key.user_key)
    notif = next((n for n in notifications if n["id"] == notification_id), None)
    if not notif:
        raise HTTPException(status_code=404, detail="Notification not found")
    
    idx = next((i for i, a in enumerate(notifications) if a["id"] == notification_id), None)
    if idx is None:
        raise HTTPException(404, "Notification not found")
    notifications.pop(idx)
    data = {"detail": "Notification deleted"}

    delete_notifications(notification_id)

    return JSONResponse(content=data, media_type="application/json; charset=utf-8")


@app.post("/devices/create")
async def create_device(request: Request):
    
    raw_body = await request.body()
    try:
        body = raw_body.decode('euckr')
    except:
        body = raw_body.decode('utf8')
    data = json.loads(body)

    user_key = data['user_key']
    devices = get_devices(user_key)
    print(data)
    new_id = max(d["id"] for d in devices) + 1 if devices else 1
    device = {
        "id": new_id,
        "name": data['name'],
        "url": data['url'],
        "roi": data['roi'],
        "status": "Normal"
    }
    devices.append(device)

    data = {"id": new_id, "detail": f"Device {new_id} created"}

    add_devices(user_key, device)

    return JSONResponse(content=data, media_type="application/json; charset=utf-8")      

@app.post("/devices/info/{device_id}")
async def get_device_info(user_key: UserKeyRequest, device_id: int):
    devices = get_devices(user_key.user_key)
    device = next((d for d in devices if d["id"] == device_id), None)
    if not device:
        raise HTTPException(404, "Device not found")

    data = {
        "id": device["id"],
        "name": device["name"],
        "url": device["url"],
        "roi": device["roi"],
    }

    return JSONResponse(content=data, media_type="application/json; charset=utf-8")     


@app.post("/devices/update/{device_id}")
async def update_device(device_id: int, request: Request):    
    raw_body = await request.body()
    try:
        body = raw_body.decode('euckr')
    except:
        body = raw_body.decode('utf8')

    device = json.loads(body)
    devices = get_devices(device['user_key'])
    print(device)
    idx = next((i for i, d in enumerate(devices) if d["id"] == device_id), None)
    if idx is None:
        raise HTTPException(404, "Device not found")
    devices[idx]["name"] = device['name']
    devices[idx]["url"] = device['url']
    devices[idx]["roi"] = device['roi']

    print(devices[idx]["name"], devices[idx]["url"], devices[idx]["roi"])

    data = {"detail": "Device updated"}

    update_devices(device_id, device['name'], device['url'], device['roi'])


    return JSONResponse(content=data, media_type="application/json; charset=utf-8")

@app.post("/devices/remove/{device_id}")
async def delete_device(user_key: UserKeyRequest, device_id: int):
    devices = get_devices(user_key.user_key)
    idx = next((i for i, d in enumerate(devices) if d["id"] == device_id), None)
    if idx is None:
        raise HTTPException(404, "Device not found")
    devices.pop(idx)

    data = {"detail": f"Device {device_id} deleted"}

    delete_devices(device_id)


    return JSONResponse(content=data, media_type="application/json; charset=utf-8")

@app.get("/devices/roi/{device_id}")
async def get_device_image_with_roi(user_key: str, device_id: int):
    devices = get_devices(user_key)
    device = next((d for d in devices if d["id"] == device_id), None)
    if not device:
        raise HTTPException(404, "Device not found")
    
    cap = cv2.VideoCapture(device["url"])
    success, frame = cap.read()
    cap.release()

    image = Image.fromarray(frame)
    width, height = image.size

    # ROI 비율을 실제 픽셀 좌표로 변환
    roi = device["roi"]
    x1 = int(roi['left']/100.0 * width)
    y1 = int(roi['top']/100.0 * height)
    x2 = int(roi['right']/100.0 * width)
    y2 = int(roi['bottom']/100.0 * height)

    draw = ImageDraw.Draw(image)
    draw.rectangle([x1, y1, x2, y2], outline="red", width=5)

    buf = BytesIO()
    image.save(buf, format="JPEG")
    buf.seek(0)

    return StreamingResponse(buf, media_type="image/jpeg")

@app.post("/alarms")
async def get_alarms_info(user_key: UserKeyRequest):

    data = get_alarms(user_key.user_key)
    return JSONResponse(content=data, media_type="application/json; charset=utf-8")

@app.post("/alarms/info/{alarm_id}")
async def get_alarm_info(user_key: UserKeyRequest, alarm_id: int):
    alarms = get_alarms(user_key.user_key)
    alarm = next((d for d in alarms if d["id"] == alarm_id), None)
    if not alarm:
        raise HTTPException(404, "Alarm rule not found")
    # ROI 포함 텍스트 정보 반환

    data = {
        "id": alarm["id"],
        "name": alarm["name"],
        "sensitivity": alarm["sensitivity"],
        "description": alarm["description"]
    }

    return JSONResponse(content=data, media_type="application/json; charset=utf-8")   

@app.post("/alarms/create")
async def create_alarm(request: Request):
    raw_body = await request.body()

    try:
        body = raw_body.decode('euckr')
    except:
        body = raw_body.decode('utf8')

    alarm = json.loads(body)
    alarms = get_alarms(alarm['user_key'])

    new_id = max(a["id"] for a in alarms) + 1 if alarms else 1
    new_alarm = {
        "id": new_id,
        "name": alarm['name'],
        "description": alarm['description'],
        "sensitivity": alarm['sensitivity']
    }
    alarms.append(new_alarm)

    data = new_alarm

    add_alarms(alarm['user_key'], new_alarm)

    return JSONResponse(content=data, media_type="application/json; charset=utf-8")


@app.post("/alarms/update/{alarm_id}")
async def update_alarm(alarm_id: int, request: Request):
    raw_body = await request.body()

    print(raw_body)

    try:
        body = raw_body.decode('euckr')
    except:
        body = raw_body.decode('utf8')

    alarm = json.loads(body)

    alarms = get_alarms(alarm['user_key'])

    idx = next((i for i, a in enumerate(alarms) if a["id"] == alarm_id), None)
    if idx is None:
        raise HTTPException(404, "Alarm not found")
    alarms[idx]["name"] = alarm['name']
    alarms[idx]["description"] = alarm['description']
    alarms[idx]["sensitivity"] = alarm['sensitivity']

    data = alarms[idx]
    update_alarms(alarm_id, alarm['name'], alarm['description'], alarm['sensitivity'])

    return JSONResponse(content=data, media_type="application/json; charset=utf-8")

@app.post("/alarms/delete/{alarm_id}")
async def delete_alarm(user_key: UserKeyRequest, alarm_id: int):
    alarms = get_alarms(user_key.user_key)

    idx = next((i for i, a in enumerate(alarms) if a["id"] == alarm_id), None)
    if idx is None:
        raise HTTPException(404, "Alarm not found")
    alarms.pop(idx)
    data = {"detail": "Alarm deleted"}

    delete_alarms(alarm_id)

    return JSONResponse(content=data, media_type="application/json; charset=utf-8")
