YOLOv8 Live Webcam Detection 

This project demonstrates real-time object detection using Ultralytics YOLOv8
 and a webcam feed.
It captures frames from your camera, performs inference, and displays annotated detections in real time.

 Features

Live object detection from webcam (cv2.VideoCapture).

Uses pretrained YOLOv8 models (yolov8n.pt by default).

Press q to quit the live stream.

Easily switch between different YOLOv8 model sizes (n, s, m, l, x).

Compatible with Windows, Linux, and macOS.





Clone this repository

git clone <your-repo-url>
cd yolo_webcam_repo


Create & activate a virtual environment (recommended)

python -m venv venv
source venv/bin/activate    # Linux / macOS
venv\Scripts\activate       # Windows


Install dependencies

pip install -r requirements.txt

 Run Detection

Run the script:

python detect.py


A window will open showing YOLOv8 annotated detections.

Press q to quit.
 Customization
1. Change Model

By default, the script loads:

model = YOLO("yolov8n.pt")


You can switch to:

yolov8s.pt → small

yolov8m.pt → medium

yolov8l.pt → large

yolov8x.pt → extra large

2. Change Webcam Source

Default cap = cv2.VideoCapture(0) → system webcam

Use 1 or 2 for external cameras.

Use a video file instead:

cap = cv2.VideoCapture("video.mp4")

3. Save Annotated Video

Add these lines in the loop:

fourcc = cv2.VideoWriter_fourcc(*"XVID")
out = cv2.VideoWriter("output.avi", fourcc, 20.0, (640,480))
...
out.write(annotated_frame)

Training on Custom Dataset

You can fine-tune YOLOv8 on your own dataset.
Dataset format: YOLO format (images + labels in txt).

Example command:

yolo detect train data=data.yaml model=yolov8n.pt epochs=50 imgsz=640


data.yaml should specify paths to train/val sets and class names.

Replace yolov8n.pt with other model sizes as needed.

Trained weights will be saved under runs/detect/train/weights/best.pt.

You can then update detect.py to load your custom model:

model = YOLO("runs/detect/train/weights/best.pt")

 Troubleshooting

cv2.imshow not found → uninstall opencv-python-headless and install opencv-contrib-python.

Black screen / cannot open webcam → check cap = cv2.VideoCapture(0) (try 1 or 2).

YOLO weights not found → Ultralytics auto-downloads them. Or place .pt files in models/.
