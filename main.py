#importing the necesary libraries
import os
import time
import playsound #using for playing sound
import speech_recognition as sr #using for speech recognition
from gtts import gTTS #Google Text-to-Speech.

#Creating a function Speak
def speak(text):
    tts=gTTS(text,lang='en')
    filename='voice.mp3'
    tts.save(filename)
    playsound.playsound(filename)



#Creating a function of getting audio
def get_audio():
    r=sr.Recognizer()
    with sr.Microphone() as source:
        audio=r.listen(source)
        said=""

        try:
            said= r.recognize_google(audio)
            print(said)
        except Exception as e:
            print("Exception: ",str(e))
    return said

# speak('Hello Ritik')
# get_audio()

text=get_audio()

if "hello" in text:
    speak('Hello,How are you?')

if "What is your name?" in text:
    speak('My name is Robo')