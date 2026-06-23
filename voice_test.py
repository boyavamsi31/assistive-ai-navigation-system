from gtts import gTTS
from playsound import playsound

tts = gTTS("Hello Vamsi. Testing voice.")
tts.save("test.mp3")

playsound("test.mp3")