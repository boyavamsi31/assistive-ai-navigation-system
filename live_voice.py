import speech_recognition as sr
import time

recognizer = sr.Recognizer()

while True:

    try:

        with sr.Microphone() as source:

            print("Listening...")

            recognizer.adjust_for_ambient_noise(source, duration=0.5)

            audio = recognizer.listen(
                source,
                timeout=5,
                phrase_time_limit=5
            )

        command = recognizer.recognize_google(audio).lower()

        print("Command:", command)

        with open("command.txt", "w") as f:
            f.write(command)

        if command == "exit":
            break

        time.sleep(1)

    except Exception as e:

        print("Voice Error:", e)