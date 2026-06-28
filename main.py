from ultralytics import YOLO
import cv2
import easyocr
from gtts import gTTS
from playsound import playsound
from emergency import emergency_alert
import time
import os
from gps_navigation import search_place, get_route, get_directions

# Initialize EasyOCR
reader = easyocr.Reader(['en'])

running = True
last_sentence = ""
last_time = 0
current_location = "Agiripalli"

def speak(text):
    print(text)
    try:
        tts = gTTS(text=text, lang="en")
        tts.save("voice.mp3")
        playsound("voice.mp3")
        if os.path.exists("voice.mp3"):
            os.remove("voice.mp3")
    except Exception as e:
        print("Voice Error:", e)


print("Loading YOLO Model...")
model = YOLO("yolov8n.pt")
print("YOLO Loaded Successfully")

'''cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("Camera not found")
    exit()
'''
print("Camera Started")
print("Say commands like:")
print("Navigate to <destination>")
print("Read text")
print("Emergency")
print("Exit")
print("Press Q to Exit")

while True:
    ret, frame = cap.read()
    if not ret:
        break

    # 1. Object Detection Processing
    results = model(frame, verbose=False)
    annotated_frame = results[0].plot()
    object_messages = []

    for box in results[0].boxes:
        cls = int(box.cls[0])
        label = model.names[cls]
        x1, y1, x2, y2 = box.xyxy[0]

        width = x2 - x1
        height = y2 - y1
        area = width * height

        frame_center = frame.shape[1] // 2
        object_center = (x1 + x2) / 2

        if object_center < frame_center - 100:
            position = "left"
        elif object_center > frame_center + 100:
            position = "right"
        else:
            position = "ahead"

        if area > 100000:
            message = f"Warning {label} very close on the {position}"
        else:
            message = f"{label} on the {position}"

        object_messages.append(message)

    sentence = ", ".join(object_messages)
    current_time = time.time()

    if sentence and sentence != last_sentence and current_time - last_time > 2:
        speak(sentence)
        last_sentence = sentence
        last_time = current_time
    
    # 2. Command File Polling
    try:
        with open("command.txt", "r") as f:
            command = f.read().strip().lower()
    except:
        command = ""

    # 3. Corrected Command Processing Block
    if command != "":
        with open("command.txt", "w") as f:
            f.write("")

        if command.startswith("navigate to"):
            destination = command.replace("navigate to", "").strip()
            speak("Searching for " + destination)

            start = search_place(current_location)
            end = search_place(destination)

            if start is None:
                speak("Current location not found")
            elif end is None:
                speak("Destination not found")
            else:
                route = get_route(start, end)
                if route is None:
                    speak("Unable to calculate route")
                else:
                    directions = get_directions(route)
                    speak("Navigation started")
                    for d in directions:
                        print(d)
                    if directions:
                        speak(directions[0])

        elif command == "read text":
            results_text = reader.readtext(frame)
            detected_text = ""
            for r in results_text:
                detected_text += r[1] + " "

            if detected_text.strip():
                speak("Text detected " + detected_text)
            else:
                speak("No text detected")

        elif command == "emergency":
            emergency_alert()
            speak("Emergency alert activated")

        elif command == "exit":
            speak("Closing application")
            running = False
            break

    # 4. UI Rendering
    cv2.imshow("Assistive AI Navigation System", annotated_frame)

    key = cv2.waitKey(1) & 0xFF
    if key == ord('q') or key == 27:
        running = False
        print("Exiting...")
        break

cap.release()
cv2.destroyAllWindows()