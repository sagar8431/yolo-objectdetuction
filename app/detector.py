from ultralytics import YOLO
import os

model = YOLO("yolov8n.pt")

def detect_objects(image_path):
    results = model(image_path)

    output_path = os.path.join("app/static/uploads", "output.jpg")
    results[0].save(filename=output_path)

    detected_objects = []

    for box in results[0].boxes:
        class_id = int(box.cls[0])
        confidence = float(box.conf[0])
        class_name = model.names[class_id]

        detected_objects.append(
            f"{class_name} ({confidence:.2f})"
        )

    return "static/uploads/output.jpg", detected_objects