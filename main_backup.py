from ultralytics import YOLO
import cv2
import time
import speech_recognition as sr
import pyttsx3
import threading

# -----------------------
# Voice Output Function
# -----------------------
def speak(text):
    print(text)

    def voice():
        try:
            engine = pyttsx3.init()
            engine.setProperty("rate", 170)
            engine.say(text)
            engine.runAndWait()
            engine.stop()
        except Exception as e:
            print("Voice Error:", e)

    threading.Thread(target=voice, daemon=True).start()

# -----------------------
# Voice Command Function
# -----------------------
def listen_command():

    recognizer = sr.Recognizer()

    with sr.Microphone() as source:

        print("Listening for command...")

        recognizer.adjust_for_ambient_noise(source, duration=1)

        audio = recognizer.listen(
            source,
            timeout=5,
            phrase_time_limit=5
        )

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
print("Loading YOLO Model...")
model = YOLO("yolov8n.pt")
print("YOLO Loaded Successfully")

# -----------------------
# Camera
# -----------------------
cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("Camera not found")
    exit()

print("Camera Started")
print("Press Q to Exit")

last_sentence = ""
last_time = 0

# -----------------------
# Main Loop
# -----------------------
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

    # Every 3 seconds check
    if current_time - last_time > 3:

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

            # Speak only if changed
            if sentence != last_sentence:

                speak(sentence)

                last_sentence = sentence

        last_time = current_time

    cv2.imshow(
        "Assistive AI Navigation System",
        annotated_frame
    )

    key = cv2.waitKey(1) & 0xFF

    if key == ord('q') or key == 27:
        print("Exiting...")
        break

# -----------------------
# Cleanup
# -----------------------
cap.release()
cv2.destroyAllWindows()