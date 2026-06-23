import speech_recognition as sr

recognizer = sr.Recognizer()

with sr.Microphone() as source:

    print("Listening...")

    recognizer.adjust_for_ambient_noise(source)

    audio = recognizer.listen(source)

try:

    command = recognizer.recognize_google(audio).lower()

    print("You said:", command)

    if "college" in command:
        print("Navigating to College")

    elif "home" in command:
        print("Navigating to Home")

    elif "emergency" in command:
        print("Emergency Alert Activated")

    elif "stop" in command:
        print("Stopping System")

    else:
        print("Command Not Recognized")

except Exception as e:
    print("Could not understand")