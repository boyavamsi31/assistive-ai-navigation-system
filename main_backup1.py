from ultralytics import YOLO
from gtts import gTTS
from playsound import playsound
import os
import cv2
import time
import speech_recognition as sr
import easyocr

def speak(text):
    print(text)

    try:
        tts = gTTS(text=text, lang='en')
        tts.save("voice.mp3")

        playsound("voice.mp3")

        if os.path.exists("voice.mp3"):
            os.remove("voice.mp3")

    except Exception as e:
        print("Voice Error:", e)

def listen_command():

    recognizer = sr.Recognizer()

    try:
        with sr.Microphone() as source:

            print("Listening for command...")

            recognizer.adjust_for_ambient_noise(source, duration=1)

            audio = recognizer.listen(
                source,
                timeout=5,
                phrase_time_limit=5
            )

        command = recognizer.recognize_google(audio).lower()

        print("You said:", command)

        return command

    except:
        return ""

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

print("Loading YOLO Model...")
model = YOLO("yolov8n.pt")
print("YOLO Loaded Successfully")
reader = easyocr.Reader(['en'])

cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("Camera not found")
    exit()

print("Camera Started")
print("Press Q to Exit")

last_sentence = ""
last_time = 0

while True:

    ret, frame = cap.read()

    if not ret:
        break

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

    if (
        sentence
        and sentence != last_sentence
        and current_time - last_time > 2
    ):

        speak(sentence)

        last_sentence = sentence
        last_time = current_time

    cv2.imshow(
        "Assistive AI Navigation System",
        annotated_frame
    )
    cv2.imshow(
        "Assistive AI Navigation System",
        annotated_frame
    )

    key = cv2.waitKey(1) & 0xFF

    if key == ord('o'):

        results_text = reader.readtext(frame)

        detected_text = ""

        for r in results_text:
            detected_text += r[1].replace("|", "") + " "

        if detected_text.strip():
            speak("Text detected " + detected_text)

        else:
            speak("No text detected")

    if key == ord('q') or key == 27:
        print("Exiting...")
        break

cap.release()
cv2.destroyAllWindows()