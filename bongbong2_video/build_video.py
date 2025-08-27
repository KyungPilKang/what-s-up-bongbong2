import cv2
import math
import numpy as np
from PIL import ImageFont, ImageDraw, Image

# === CONFIGURATION ===
video_sequence = [
    {"file": "main_video.mp4", "effect": "fade", "highlights": [
            {"start": 54, "end": 57, "region": (422, 493, 1326, 68), "color": (0, 255, 255), "opacity": 0.3, "blink": True, "blink_rate": 1},
            {"start": 70, "end": 72, "region": (494, 478, 424, 170), "color": (0, 255, 255), "opacity": 0.3, "blink": True, "blink_rate": 1},
            {"start": 76, "end": 78, "region": (558, 277, 1100, 330), "color": (0, 255, 255), "opacity": 0.3, "blink": True, "blink_rate": 1},
            {"start": 78, "end": 80, "region": (558, 610, 1100, 330), "color": (0, 0, 255), "opacity": 0.3, "blink": True, "blink_rate": 1},
            {"start": 119, "end": 122, "region": (400, 500, 1200, 100), "color": (0, 255, 255), "opacity": 0.3, "blink": True, "blink_rate": 1},
            {"start": 126, "end": 130, "region": (778, 440, 600, 42), "color": (0, 255, 255), "opacity": 0.3, "blink": True, "blink_rate": 1},
        ], "overlays": [
            {
                "path": "alert.mp4",
                "src_region": (0, 60, 540, 1140), 
                "dst_region": (0, 0, 540, 1080), 
                "src_timeline": (4, 13), 
                "dst_timeline": (126, 135) 
            },
            {
                "path": "yolo.mp4",
                "mode": "opacity",
                "src_timeline": (2, 7), 
                "dst_timeline": (72, 77),
                "opacity": 0.6
            },
            {
                "path": "ollama.mp4",
                "mode": "opacity",
                "src_timeline": (2, 7), 
                "dst_timeline": (119, 124),
                "opacity": 0.6
            }

        ],
        "image_overlays": [
            {
                "path": "choonbong_face.png",
                "src_region": (0, 0, 450, 450),
                "dst_region": (1660, 0, 1920, 260),
                "dst_timeline": (1, 50)
            },
            {
                "path": "choonbong_side.png",
                "src_region": (0, 0, 392, 394),
                "dst_region": (1660, 0, 1920, 260),
                "dst_timeline": (50, 100)
            },
            {
                "path": "choonbong_back.png",
                "src_region": (0, 0, 382, 394),
                "dst_region": (1660, 0, 1920, 260),
                "dst_timeline": (100, 145)
            }
        ],
        
        "subtitles": [
         {"text": "와썹봉봉2 시스템이 모니터링하는 반려동물의 상황을 확인할 수 있는 대시보드 입니다", "start": 2, "end": 6},
         {"text": "이 페이지에서는 rtsp스트리밍 프로토콜로 연동된 카메라의 실시간 화면을 보여주고 있습니다", "start": 11, "end": 13 },
         {"text": "현재 rtsp로부터 스틸 이미지를 받아오고 있습니다", "start": 14, "end": 17},
         {"text": "데모영상에서는 다른 타임라인의 영상들을 사용했으나 실제로는 가정에 설치된 여러 CCTV의 영상들이 이곳에 표시됩니다", "start": 19, "end": 23},
         {"text": "새로고침을 해보면 rtsp 정지영상을 다시 받아옵니다", "start": 23, "end": 30},
         {"text": "시간이 흐른 시점에서의 rtsp 정지영상을 다시 받아오는 것을 확인할 수 있습니다", "start": 32, "end": 34},
         {"text": "사용하지 않는 카메라는 삭제가 가능합니다", "start": 35, "end": 37},
         {"text": "이번에는 새로운 카메라를 추가해보겠습니다", "start": 38, "end": 40},
         {"text": "카메라의 이름과 rtsp 주소를 입력하고", "start": 41, "end": 44},
         {"text": "YOLO 모델이 인식할 인식 영역을 지정합니다(좌상단, 우하단 좌표)", "start": 45, "end": 50},
         {"text": "추가된 카메라를 확인할 수 있습니다", "start": 54, "end": 57},
         {"text": "이번에는 기존의 설정을 수정해봅니다", "start": 58, "end": 61},
         {"text": "인식영역의 우하단 좌표를 위로 올려봅니다", "start": 62, "end": 67},
         {"text": "인식영역이 줄어들은 것을 확인할 수 있습니다", "start": 70, "end": 72},
         {"text": "알람이 발생한 이력을 확인해보겠습니다", "start": 73, "end": 75},
         {"text": "총 2건이 조회되는데 위에 있는 알람 이력은 반려동물이 짖고있는 장면으로 적절해보입니다", "start": 76, "end": 78},
         {"text": "그러나 아래에 있는 이력은 오탐으로 보입니다", "start": 78, "end": 80},              
         {"text": "잘못 탐지된 이력은 이렇게 삭제할 수 있습니다", "start": 81, "end": 83},
         {"text": "탐지 성능을 개선하기 위해서는 감지RULE에서 프롬프트 규칙을 잘 설정해주면 됩니다", "start": 87, "end": 90},
         {"text": "짖는 행동에 대한 분류값과 정의, 민감도 설정", "start": 91, "end": 92},
         {"text": "낙상 사고에 대한 분류값과 정의, 민감도 설정", "start": 92, "end": 93},
         {"text": "이들을 이용해 조합된 프롬프트를 멀티모달 LLM에게 전달할 것입니다", "start": 94, "end": 96},
         {"text": "프롬프트를 수정해보겠습니다", "start": 98, "end": 100},
         {"text": "민감도는 0부터 100까지 설정가능하며 프롬프트 문장으로 전달될 것입니다", "start": 101, "end": 103},
         {"text": "새로운 감지RULE을 설정하면 더 긴 프롬프트를 이용해 멀티모달 LLM에게 질의할 수 있습니다", "start": 107, "end": 116},
         {"text": "이제 3개의 분류값과 설명을 프롬프트로 전달하게 될 것입니다", "start": 119, "end": 122},
         {"text": "알람 내용을 Slack으로 받을 수 있습니다", "start": 123, "end": 125},
         {"text": "개인정보에 Slack Webhook URL을 기재하면 휴대폰으로 알람을 받게 됩니다", "start": 126, "end": 130},
         {"text": "이러한 부분은 향후 와썹봉봉3에서 모바일 앱으로 재구성 될 예정입니다", "start": 131, "end": 135},
         {"text": "이상으로 와썹봉봉2 대시보드의 화면 설명을 마칩니다", "start": 136, "end": 138},
         {"text": "감사합니다", "start": 138, "end": 140}
     ]}
]

# ===============================
# Top-right black mask + overlay text configuration
# ===============================
top_right_mask = {
    "width": 260,
    "height": 260,  # 두 줄 들어갈 공간
    "title": "와썹봉봉2",  # 고정 텍스트
    "font_path": "MaruBuri-Bold.ttf",
    "font_size_title": 34,
    "font_size_status": 28,
    "color": (255, 255, 255),
    "start_sec": 2,
    "end_sec": 144,
    "timeline_texts": [
        {"start": 11, "end": 34, "text": "모니터링 화면"},
        {"start": 35, "end": 72,  "text": "카메라 설정"},
        {"start": 73, "end": 83, "text": "알람 이력 조회"},
        {"start": 87, "end": 122, "text": "감지RULE 설정"},
        {"start": 123, "end": 135, "text": "모바일 알림"},
        {"start": 136, "end": 140, "text": "감사합니다!"},
    ]
}



output_path = "final_output_w_caption_mask.mp4"
fps = 25
width = 1920
height = 1080

# ===============================
# Helper functions
# ===============================
def draw_subtitle(frame, text, font_path="MaruBuri-Bold.ttf", font_size=32):
    img_pil = Image.fromarray(frame)
    draw = ImageDraw.Draw(img_pil)
    font = ImageFont.truetype(font_path, font_size)

    bbox = draw.textbbox((0, 0), text, font=font)
    text_width = bbox[2] - bbox[0]
    text_height = bbox[3] - bbox[1]

    x = 50
    y = frame.shape[0] - text_height - 40

    draw.text((x + 2, y + 2), text, font=font, fill=(0, 0, 0))
    draw.text((x, y), text, font=font, fill=(255, 255, 255))

    return np.array(img_pil)

def draw_highlight(frame, region, color=(255, 255, 0), opacity=0.4):
    x, y, w, h = region
    overlay = frame.copy()
    cv2.rectangle(overlay, (x, y), (x + w, y + h), color, -1)
    return cv2.addWeighted(overlay, opacity, frame, 1 - opacity, 0)

def draw_blinking_highlight(frame, region, color=(0, 255, 255), base_opacity=0.4, blink_rate=2, current_sec=0):
    alpha = base_opacity * (0.5 * (1 + math.sin(2 * math.pi * blink_rate * current_sec)))
    x, y, w, h = region
    overlay = frame.copy()
    cv2.rectangle(overlay, (x, y), (x + w, y + h), color, -1)
    return cv2.addWeighted(overlay, alpha, frame, 1 - alpha, 0)

def draw_top_right_mask(frame, config, current_sec):
    x1 = width - config["width"]
    y1 = 0
    x2 = width
    y2 = config["height"]

    # Always black rectangle
    frame[y1:y2, x1:x2] = 0

    if config["start_sec"] <= current_sec <= config["end_sec"]:
        img_overlay = np.zeros((config["height"], config["width"], 3), dtype=np.uint8)
        img_pil = Image.fromarray(img_overlay)
        draw = ImageDraw.Draw(img_pil)

        half_height = config["height"] // 2

        # Title (Fixed text) - Upper half
        font_title = ImageFont.truetype(config["font_path"], config["font_size_title"])
        title_x = 10
        title_y = (half_height - config["font_size_title"]) // 2
        draw.text((title_x, title_y), config["title"], font=font_title, fill=config["color"])

        # Status (Changable text) - Lower half
        active_text = None
        for item in config["timeline_texts"]:
            if item["start"] <= current_sec <= item["end"]:
                active_text = item["text"]
                break
        if active_text:
            font_status = ImageFont.truetype(config["font_path"], config["font_size_status"])
            status_x = 10
            status_y = half_height + (half_height - config["font_size_status"]) // 2
            draw.text((status_x, status_y), active_text, font=font_status, fill=config["color"])

        frame[y1:y2, x1:x2] = np.array(img_pil)

    return frame



def fade_in(cap, out, duration_sec, width, height, fps):
    frames = []
    while True:
        ret, frame = cap.read()
        if not ret:
            break
        frame = cv2.resize(frame, (width, height))
        frames.append(frame)

    fade_frames = int(fps * duration_sec)
    for i in range(min(fade_frames, len(frames))):
        alpha = (i + 1) / fade_frames
        blended = (frames[i].astype("float32") * alpha).astype("uint8")
        out.write(blended)

    for i in range(fade_frames, len(frames)):
        out.write(frames[i])

    return frames[-1] if frames else np.zeros((height, width, 3), dtype=np.uint8)


def fade_in(cap, out, duration_sec, width, height, fps):
    frames = []
    while True:
        ret, frame = cap.read()
        if not ret:
            break
        frame = cv2.resize(frame, (width, height))
        frames.append(frame)

    fade_frames = int(fps * duration_sec)
    for i in range(min(fade_frames, len(frames))):
        alpha = (i + 1) / fade_frames
        blended = (frames[i].astype("float32") * alpha).astype("uint8")
        out.write(blended)

    for i in range(fade_frames, len(frames)):
        out.write(frames[i])

    return frames[-1] if frames else np.zeros((height, width, 3), dtype=np.uint8)


def fade_out(frame, out, duration_sec, width, height, fps):
    frame = cv2.resize(frame, (width, height))
    for i in range(int(fps * duration_sec)):
        alpha = 1.0 - (i + 1) / (fps * duration_sec)
        blended = (frame.astype("float32") * alpha).astype("uint8")
        out.write(blended)


def overlay_on_left(base_frame, overlay_frame):
    h, w = base_frame.shape[:2]
    overlay_resized = cv2.resize(overlay_frame, (w // 2, h))
    base_frame[:, :w // 2] = overlay_resized
    return base_frame


def overlay_top_left_quarter(base_frame, overlay_frame):
    h, w = base_frame.shape[:2]
    overlay_resized = cv2.resize(overlay_frame, (w // 2, h // 2))
    base_frame[:h // 2, :w // 2] = overlay_resized
    return base_frame

def draw_video_overlay(frame, ov, overlay_caps, current_sec, fps):
    # Ensure cap opened
    if ov["path"] not in overlay_caps:
        overlay_caps[ov["path"]] = cv2.VideoCapture(ov["path"])

    cap = overlay_caps[ov["path"]]
    src_start, src_end = ov["src_timeline"]
    dst_start, dst_end = ov["dst_timeline"]

    # Calculate relative position in destination timeline
    dst_progress = current_sec - dst_start
    src_time = src_start + dst_progress

    # Skip if out of range
    if not (dst_start <= current_sec <= dst_end):
        return frame

    # Seek overlay video to src_time
    cap.set(cv2.CAP_PROP_POS_FRAMES, int(src_time * fps))
    ret, overlay_frame = cap.read()
    if not ret:
        return frame

    # Crop source region
    sx, sy, sw, sh = ov["src_region"]
    overlay_cropped = overlay_frame[sy:sy+sh, sx:sx+sw]

    # Resize & paste into destination region
    dx, dy, dw, dh = ov["dst_region"]
    overlay_resized = cv2.resize(overlay_cropped, (dw, dh))
    frame[dy:dy+dh, dx:dx+dw] = overlay_resized
    return frame

def draw_image_overlay(frame, ov):
    img = cv2.imread(ov["path"])
    if img is None:
        return frame

    # crop
    x1, y1, x2, y2 = ov["src_region"]
    img_crop = img[y1:y2, x1:x2]

    # resize
    dx1, dy1, dx2, dy2 = ov["dst_region"]
    dst_w, dst_h = dx2 - dx1, dy2 - dy1
    img_resized = cv2.resize(img_crop, (dst_w, dst_h))

    # overlay
    frame[dy1:dy2, dx1:dx2] = img_resized
    return frame

def overlay_full_opacity_with_timeline(base_frame, ov, overlay_caps, current_sec, fps):
    """
    Overlay an entire frame on top of the base_frame with given opacity,
    mapping src_timeline to dst_timeline.
    """
    # Ensure overlay cap is opened
    if ov["path"] not in overlay_caps:
        overlay_caps[ov["path"]] = cv2.VideoCapture(ov["path"])

    cap_ov = overlay_caps[ov["path"]]
    src_start, src_end = ov["src_timeline"]
    dst_start, dst_end = ov["dst_timeline"]

    # Skip if outside dst_timeline
    if not (dst_start <= current_sec <= dst_end):
        return base_frame

    # Map current main video time to overlay video time
    overlay_time_sec = src_start + (current_sec - dst_start)
    cap_ov.set(cv2.CAP_PROP_POS_FRAMES, int(overlay_time_sec * fps))
    ret, overlay_frame = cap_ov.read()
    if not ret:
        return base_frame

    # Resize if needed (skip if same resolution)
    if overlay_frame.shape[:2] != base_frame.shape[:2]:
        overlay_frame = cv2.resize(overlay_frame, (base_frame.shape[1], base_frame.shape[0]))

    opacity = ov.get("opacity", 0.5)
    return cv2.addWeighted(overlay_frame, opacity, base_frame, 1 - opacity, 0)


def zoom_right_center(frame, scale=1.5):
    h, w = frame.shape[:2]
    cx, cy = int(w * 0.75), h // 2
    rx, ry = int(w / (2 * scale)), int(h / (2 * scale))
    left = max(cx - rx, 0)
    right = min(cx + rx, w)
    top = max(cy - ry, 0)
    bottom = min(cy + ry, h)
    cropped = frame[top:bottom, left:right]
    return cv2.resize(cropped, (w, h))



import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

# === Intro ===
W, H = 1920, 1080
FPS = 25
FONT_PATH = "MaruBuri-Bold.ttf" 

# 글자 시퀀스 (텍스트, 지속 시간 초)
sequence = [
    ("", 1), 
    ("What's", 0.5),
    ("Up", 0.5),
    ("Bong", 0.5),
    ("Bong", 0.5),
    ("What's", 0.5),
    ("Up", 0.5),
    ("Bong", 0.5),
    ("Bong", 0.5),
    ("What's up\n(무슨일이니)", 2),
    ("Bongbong\n(봉봉아:반려견애칭)", 2),
    ("반려동물", 1),
    ("안전 프로젝트", 1),
    ("와", 0.5),
    ("와썹", 0.5),
    ("와썹봉", 0.5),
    ("와썹봉봉", 0.5),
    ("여러분의", 1),
    ("CCTV를", 1),
    ("등록만", 1),
    ("하시면", 1),
    ("와", 0.5),
    ("썹", 0.5),
    ("봉", 0.5),
    ("봉이가", 0.5),
    ("찾고(YOLO)", 1),
    ("토론해서(LLM)", 1),
    ("알려줍니다(Slack)", 2),
    ("2025", 1),
    ("오픈소스 개발자대회", 1),
    ("안전부문 출품작", 1),
    ("와", 0.5),
    ("와썹", 0.5),
    ("와썹봉", 0.5),
    ("와썹봉봉", 0.5),
    ("동영상", 1),
    ("편집마저", 1),
    ("오픈소스인(OpenCV)", 1),
    ("와", 0.5),
    ("썹", 0.5),
    ("봉", 0.5),
    ("봉", 0.5),
    ("와썹봉봉2", 0.5),
    ("시작합니다", 2), 
]

# 색상 목록 (R,G,B)
colors = [
    (65, 105, 225),   # 로열 블루
    (0, 206, 209),    # 다크 터콰이즈
    (60, 179, 113),   # 미디엄 시 그린
    (186, 85, 211),   # 미디엄 오키드
    (255, 215, 0),    # 골드
    (255, 182, 193),  # 라이트 핑크
    (255, 140, 0),    # 다크 오렌지
    (176, 224, 230)   # 파우더 블루
]

# === 영상 생성 ===
fourcc = cv2.VideoWriter_fourcc(*"mp4v")
out = cv2.VideoWriter(output_path, fourcc, fps, (width, height))
font = ImageFont.truetype(FONT_PATH, 150)

color_index = 0
for text, duration in sequence:
    num_frames = int(duration * FPS)
    for _ in range(num_frames):
        # 배경 (검정)
        img = Image.new("RGB", (W, H), (0,0,0))
        draw = ImageDraw.Draw(img)

        # 글자 색상 변경 (빈 화면이면 색 변경 없음)
        if text.strip():
            color = colors[color_index % len(colors)]
        else:
            color = (0,0,0)

        # 글자 크기 위치 계산
        text_bbox = draw.multiline_textbbox((0,0), text, font=font, align="center")
        text_w = text_bbox[2] - text_bbox[0]
        text_h = text_bbox[3] - text_bbox[1]
        x = (W - text_w) // 2
        y = (H - text_h) // 2

        draw.multiline_text((x, y), text, font=font, fill=color, align="center")

        # PIL → OpenCV
        frame = cv2.cvtColor(np.array(img), cv2.COLOR_RGB2BGR)
        out.write(frame)

    # Next color index
    color_index += 1


# ===============================
# MAIN PROCESS
# ===============================
fourcc = cv2.VideoWriter_fourcc(*'mp4v')
# out = cv2.VideoWriter(output_path, fourcc, fps, (width, height))
prev_frame = None
overlay_caps = {}

for idx, step in enumerate(video_sequence):
    cap = cv2.VideoCapture(step["file"])
    overlay_path, overlay_mode = step.get("overlay", (None, None))    
    overlay_start_sec = step.get("overlay_start_sec", 3)
    zoom_enabled = step.get("zoom", False)
    zoom_start_sec = step.get("zoom_start_sec", 3)
    overlay_cap = None

    if overlay_path:
        if overlay_path not in overlay_caps:
            overlay_cap = cv2.VideoCapture(overlay_path)
            overlay_cap.set(cv2.CAP_PROP_POS_FRAMES, int(fps * 3))
            overlay_caps[overlay_path] = overlay_cap
        overlay_cap = overlay_caps[overlay_path]

    if prev_frame is not None:
        fade_out(prev_frame, out, 1.0, width, height, fps)

    frames = []
    subtitles = step.get("subtitles", [])
    highlights = step.get("highlights", [])

    while True:
        ret, frame = cap.read()
        if not ret:
            break
        frame = cv2.resize(frame, (width, height))
        current_sec = cap.get(cv2.CAP_PROP_POS_MSEC) / 1000.0
        frame_index = int(cap.get(cv2.CAP_PROP_POS_FRAMES))

        # ===== Existing overlays =====
        if overlay_cap and current_sec >= overlay_start_sec:
            ret_o, overlay_frame = overlay_cap.read()
            if ret_o:
                if overlay_mode == "left":
                    frame = overlay_on_left(frame, overlay_frame)
                elif overlay_mode == "quarter":
                    frame = overlay_top_left_quarter(frame, overlay_frame)

        # ===== Highlights =====
        for hl in highlights:
            if hl["start"] <= current_sec <= hl["end"]:
                if hl.get("blink", False):
                    frame = draw_blinking_highlight(frame, hl["region"], hl.get("color", (255, 255, 0)),
                                                    hl.get("opacity", 0.4), hl.get("blink_rate", 2), current_sec)
                else:
                    frame = draw_highlight(frame, hl["region"], hl.get("color", (255, 255, 0)), hl.get("opacity", 0.4))

        # ===== Zoom =====
        if zoom_enabled and current_sec >= zoom_start_sec:
            frame = zoom_right_center(frame)



        # ===== Top-right mask & overlay =====
        frame = draw_top_right_mask(frame, top_right_mask, current_sec)


        # ===== Fade-in at start =====
        fade_frames = int(fps * 1.0)
        if frame_index < fade_frames:
            alpha = (frame_index + 1) / fade_frames
            frame = (frame.astype("float32") * alpha).astype("uint8")


        for ov in step.get("overlays", []):
            dst_start, dst_end = ov["dst_timeline"]

            if dst_start <= current_sec <= dst_end:
                if ov.get("mode") == "opacity":
                    frame = overlay_full_opacity_with_timeline(frame, ov, overlay_caps, current_sec, fps)
                else:
                    frame = draw_video_overlay(frame, ov, overlay_caps, current_sec, fps)


        for ov in step.get("image_overlays", []):
            dst_start, dst_end = ov["dst_timeline"]
            if dst_start <= current_sec <= dst_end:
                frame = draw_image_overlay(frame, ov)

        # ===== Subtitles =====
        for subtitle in subtitles:
            if subtitle["start"] <= current_sec <= subtitle["end"]:
                frame = draw_subtitle(frame, subtitle["text"])

        # Write frame immediately
        out.write(frame)
        prev_frame = frame

    cap.release()

# === 마지막 프레임 fade out ===
if prev_frame is not None:
    fade_out(prev_frame, out, duration_sec=2.0, width=width, height=height, fps=fps)

out.release()
print("Final video saved as", output_path)
