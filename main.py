from ultralytics import YOLO
import cv2
import time
import speech_recognition as sr
from gtts import gTTS
from playsound import playsound
import os

# -----------------------
# Voice Output Function
# -----------------------
def speak(text):
    print(text)

    tts = gTTS(text=text, lang='en')
    tts.save("voice.mp3")

    playsound("voice.mp3")

    if os.path.exists("voice.mp3"):
        os.remove("voice.mp3")

# -----------------------
# Voice Command Function
# -----------------------
def listen_command():

    recognizer = sr.Recognizer()

    with sr.Microphone() as source:

        print("Listening for command...")

        recognizer.adjust_for_ambient_noise(source)

        audio = recognizer.listen(source)

    try:

        command = recognizer.recognize_google(audio).lower()

        print("You said:", command)

        return command

    except:

        return ""

# -----------------------
# Start Navigation
# -----------------------
command = listen_command()

if "college" in command:
    speak("Navigating to college")

elif "home" in command:
    speak("Navigating to home")

elif "hospital" in command:
    speak("Navigating to hospital")

elif "emergency" in command:
    speak("Emergency alert activated")

else:
    speak("Command not recognized")

# -----------------------
# YOLO Model
# -----------------------
model = YOLO("yolov8n.pt")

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

        x1, y1, x2, y2 = box.xyxy[0]

        width = x2 - x1
        height = y2 - y1

        area = width * height

        if area > 50000:
            obstacle_detected = True

    current_time = time.time()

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

            try:
                speak(sentence)

            except:
                pass

        last_time = current_time

    cv2.imshow("Assistive AI Navigation System", annotated_frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()