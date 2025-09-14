import cv2
from ultralytics import YOLO

def main():
    # Load YOLOv8 model (nano version by default)
    model = YOLO("yolov8n.pt")

    # Open webcam (0 = default)
    cap = cv2.VideoCapture(0)

    if not cap.isOpened():
        print("Error: Could not open webcam.")
        return

    while True:
        ret, frame = cap.read()
        if not ret:
            print("Error: Failed to read frame.")
            break

        # Run YOLO inference
        results = model(frame, imgsz=640, verbose=False)

        # Annotate frame
        annotated_frame = results[0].plot()

        # Show frame
        cv2.imshow("YOLOv8 Live Detection", annotated_frame)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()
