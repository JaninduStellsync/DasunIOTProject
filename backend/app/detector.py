from ultralytics import YOLO
from PIL import Image
import numpy as np

model = YOLO("models/yolov8n.pt")

def detect_objects(image):
    results = model.predict(
        source=image,
        conf=0.5,
        verbose=False
    )

    detections = []

    for result in results:
        boxes = result.boxes

        for box in boxes:
            cls = int(box.cls[0])
            confidence = float(box.conf[0])

            detections.append({
                "class": model.names[cls],
                "confidence": round(confidence, 2)
            })

    return detections