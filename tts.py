import pyttsx3

engine = pyttsx3.init()
engine.setProperty('rate', 165)
engine.setProperty('volume', 1.0)

def speak(text):
    print("AI:", text)
    engine.say(text)
    engine.runAndWait()
