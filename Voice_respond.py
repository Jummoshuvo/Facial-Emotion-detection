import speech_recognition as sr
import pyttsx3
import time
import random
import os

# -----------------------------
# CONFIG
# -----------------------------
WAKE_WORD = "moodmate"
MOOD_LOG_FILE = "mood_log.txt"

# Initialize offline TTS
engine = pyttsx3.init()

def speak(text):
    engine.say(text)
    engine.runAndWait()

# Initialize offline recognizer
recognizer = sr.Recognizer()

# Mood tips dictionary
MOOD_TIPS = {
    "sad": [
        "Try watching a funny video.",
        "Listen to your favourite songs.",
        "Go for a short walk outside.",
        "Talk to a close friend or write your feelings down."
    ],
    "happy": [
        "That's great! Keep the positive energy.",
        "Maybe celebrate your happiness by doing something creative.",
        "Share your good mood with someone."
    ],
    "angry": [
        "Try deep breathing for one minute.",
        "Drink some water and step away from stress.",
        "Write down what made you angry and tear the paper."
    ],
    "stressed": [
        "Try 5 minutes of slow breathing.",
        "Do light stretching or yoga.",
        "Take a break and drink warm tea."
    ],
    "tired": [
        "Close your eyes and rest for a few minutes.",
        "Drink some water.",
        "Do a simple stretch to refresh your body."
    ],
    "bored": [
        "Read a short comic or story.",
        "Learn something new for 5 minutes.",
        "Try a fun mini exercise."
    ]
}

# -----------------------------
# HELPER FUNCTIONS
# -----------------------------
def listen():
    with sr.Microphone() as source:
        print("🎤 Listening...")
        recognizer.adjust_for_ambient_noise(source)
        audio = recognizer.listen(source)
    try:
        print("📝 Recognizing (offline)...")
        text = recognizer.recognize_sphinx(audio)
        print("You said:", text)
        return text.lower()
    except:
        return ""

def detect_wake_word(text):
    return WAKE_WORD in text.lower()

def detect_mood(text):
    for mood in MOOD_TIPS.keys():
        if mood in text:
            return mood
    return None

def get_mood_tip(mood):
    if mood in MOOD_TIPS:
        return random.choice(MOOD_TIPS[mood])
    else:
        return "Sorry, I didn't recognize that mood. Try saying sad, happy, angry, stressed, tired, or bored."

def log_mood(mood):
    with open(MOOD_LOG_FILE, "a") as file:
        file.write(f"{time.strftime('%Y-%m-%d %H:%M:%S')} - {mood}\n")

# -----------------------------
# MAIN LOOP
# -----------------------------
speak("Hello! I am your offline MoodMate assistant. Say 'Hey MoodMate' to start.")

while True:
    text = listen()
    if not text:
        continue

    if detect_wake_word(text):
        speak("Yes, I am listening. How are you feeling today?")
        mood_text = listen()
        mood = detect_mood(mood_text)

        if not mood:
            speak("Sorry, I didn't catch your mood. Please say sad, happy, angry, stressed, tired, or bored.")
            continue

        tip = get_mood_tip(mood)
        print("MoodMate Tip:", tip)
        speak(tip)
        log_mood(mood)

        speak("You can tell me another mood whenever you want. Say 'Hey MoodMate' to start again.")
