# YOLOv8 Live Webcam Detection

Real-time object detection using YOLOv8 (by Ultralytics) and your webcam feed.  
This project captures frames from your camera, performs inference using pretrained YOLOv8 models, and displays annotated detections live.

---

## Features

- Live object detection from webcam (`cv2.VideoCapture`)
- Uses pretrained YOLOv8 models (`yolov8n.pt` by default)
- Press `q` to quit the live stream
- Easily switch between YOLOv8 model sizes (`n`, `s`, `m`, `l`, `x`)
- Compatible with Windows, Linux, and macOS

---

## Installation

### 1. Clone this repository
```bash
git clone https://github.com/your-username/yolo_webcam_repo.git
cd yolo_webcam_repo
```

### 2. Create and activate a virtual environment (recommended)
**Linux / macOS**
```bash
python -m venv venv
source venv/bin/activate
```

**Windows**
```bash
python -m venv venv
venv\Scripts\activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

---

## Run Detection

Run the script:
```bash
python detect.py
```

- A window will open showing YOLOv8 annotated detections
- Press `q` to quit

---

## Customization

### Change Model
By default, the script uses:
```python
model = YOLO("yolov8n.pt")
```

You can switch to other sizes:
| Model        | Description     |
|--------------|----------------|
| `yolov8n.pt` | Nano (default) |
| `yolov8s.pt` | Small           |
| `yolov8m.pt` | Medium          |
| `yolov8l.pt` | Large            |
| `yolov8x.pt` | Extra Large      |

---

### Change Webcam Source
Default system webcam:
```python
cap = cv2.VideoCapture(0)
```
- Use `1` or `2` for external cameras
- Or use a video file:
```python
cap = cv2.VideoCapture("video.mp4")
```

---

### Save Annotated Video
Add these lines inside your detection loop:
```python
fourcc = cv2.VideoWriter_fourcc(*"XVID")
out = cv2.VideoWriter("output.avi", fourcc, 20.0, (640,480))

# Inside loop:
out.write(annotated_frame)
```

---

## Training on Custom Dataset

You can fine-tune YOLOv8 on your own dataset in YOLO format (images + `.txt` labels).

Example command:
```bash
yolo detect train data=data.yaml model=yolov8n.pt epochs=50 imgsz=640
```

- `data.yaml` should specify paths to train/val sets and class names.
- Replace `yolov8n.pt` with other model sizes if desired.
- Trained weights will be saved to:
```
runs/detect/train/weights/best.pt
```

Then update `detect.py`:
```python
model = YOLO("runs/detect/train/weights/best.pt")
```

---

## Troubleshooting

| Issue | Solution |
|-------|----------|
| `cv2.imshow` not found | Uninstall `opencv-python-headless` and install `opencv-contrib-python` |
| Black screen / cannot open webcam | Check `cv2.VideoCapture(0)` — try `1` or `2` |
| YOLO weights not found | Ultralytics auto-downloads them, or place `.pt` files in `models/` |


## Acknowledgements

- [OpenCV](https://opencv.org/) for computer vision support

