from gtts import gTTS
from playsound import playsound
import os

def speak(text):
    tts = gTTS(text=text, lang='en')
    tts.save("voice.mp3")

    playsound("voice.mp3")

    os.remove("voice.mp3")