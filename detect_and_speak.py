from ultralytics import YOLO
import cv2
import time
from gtts import gTTS
from playsound import playsound
import os

# Load YOLO model
model = YOLO("yolov8n.pt")

# Voice function
def speak(text):
    tts = gTTS(text=text, lang='en')
    tts.save("voice.mp3")

    playsound("voice.mp3")

    if os.path.exists("voice.mp3"):
        os.remove("voice.mp3")

# Open camera
cap = cv2.VideoCapture(0)

last_time = 0

while True:

    ret, frame = cap.read()

    if not ret:
        break

    results = model(frame, verbose=False)

    annotated_frame = results[0].plot()

    detected_objects = []
    obstacle_detected = False

    for box in results[0].boxes:

        cls = int(box.cls[0])
        label = model.names[cls]

        if label not in detected_objects:
            detected_objects.append(label)

        # Estimate obstacle proximity using bounding box size
        x1, y1, x2, y2 = box.xyxy[0]

        width = x2 - x1
        height = y2 - y1

        area = width * height

        if area > 50000:
            obstacle_detected = True

    current_time = time.time()

    # Speak every 5 seconds
    if current_time - last_time > 5:

        if detected_objects:

            if obstacle_detected:
                sentence = (
                    "Warning. Obstacle ahead. "
                    + ", ".join(detected_objects)
                )
            else:
                sentence = (
                    "I detected "
                    + ", ".join(detected_objects)
                )

            print(sentence)

            try:
                speak(sentence)
            except:
                pass

        last_time = current_time

    cv2.imshow("Assistive AI", annotated_frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()