import pyttsx3
import speech_recognition as sr
import threading

# Initialize engine once
engine = pyttsx3.init()
engine.setProperty("rate", 160)

# ---------------- SPEAK FUNCTION ----------------
def speak(text):
    """Speak text in a separate thread to avoid RuntimeError"""
    def run_speech():
        engine.say(text)
        engine.runAndWait()
    threading.Thread(target=run_speech).start()

# ---------------- LISTEN FUNCTION ----------------
def listen():
    """Listen to microphone and return recognized text"""
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("🎙️ Listening...")
        r.adjust_for_ambient_noise(source)
        audio = r.listen(source)
    try:
        text = r.recognize_google(audio)
        print(f"📝 You said: {text}")
        return text
    except sr.UnknownValueError:
        print("😢 Sorry, I could not understand.")
        return ""
    except sr.RequestError:
        print("⚠️ Could not request results; check your internet.")
        return ""
