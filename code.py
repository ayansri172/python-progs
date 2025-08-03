import speech_recognition as sr
import pyttsx3
from datetime import datetime
import webbrowser
import os
import platform
import random

# Jokes and Riddles
jokes = [
    "Why don't scientists trust atoms? Because they make up everything!",
    "What do you call fake spaghetti? An im-pasta.",
    "Why was the math book sad? Because it had too many problems.",
    "Why can't your nose be 12 inches long? Because then it would be a foot!",
    "I told my computer I needed a break, and it said: 'Why not take me with you?'"
]

riddles = [
    "I’m tall when I’m young, and I’m short when I’m old. What am I? A candle.",
    "What can travel around the world while staying in the same corner? A stamp.",
    "The more of me you take, the more you leave behind. What am I? Footsteps.",
    "What comes once in a minute, twice in a moment, but never in a thousand years? The letter M."
]

# Hindi command translations
hindi_commands = {
    "गूगल खोलो": "open google",
    "ट्विटर खोलो": "open twitter",
    "व्हाट्सएप खोलो": "open whatsapp",
    "फेसबुक खोलो": "open facebook",
    "इंस्टाग्राम खोलो": "open instagram",
    "अमेज़न खोलो": "open amazon",
    "फ्लिपकार्ट खोलो": "open flipkart",
    "यूट्यूब खोलो": "open youtube",
    "समय क्या है": "what's the time",
    "तारीख क्या है": "what's the date",
    "जोक सुनाओ": "tell me a joke",
    "पहेली सुनाओ": "tell me a riddle",
    "नोटपैड खोलो": "open notepad",
    "कोड खोलो": "open code",
    "क्रोम खोलो": "open chrome",
    "बंद करो": "exit",
    "बाय": "exit",
    "सिस्टम बंद करो": "shutdown system"
}

# Initialize pyttsx3
engine = pyttsx3.init()
engine.setProperty('rate', 150)

# Language mode
current_lang = 'en'

# Set voice based on language
def set_voice(lang):
    voices = engine.getProperty('voices')
    for voice in voices:
        if lang == 'hi' and ("hi" in voice.id or "Hindi" in voice.name):
            engine.setProperty('voice', voice.id)
            return
        elif lang == 'en' and ("en" in voice.id or "English" in voice.name):
            engine.setProperty('voice', voice.id)
            return

# Speak function
def speak(text, lang=None):
    global current_lang
    if lang:
        set_voice(lang)
        current_lang = lang
    else:
        set_voice(current_lang)
    print(f"JARVIS [{current_lang.upper()}]:", text)
    engine.say(text)
    engine.runAndWait()

# Listen function
def listen():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("🎧 Listening...")
        audio = r.listen(source)
    try:
        cmd = sr.Recognize_google(audio, language="hi-IN" if current_lang == "hi" else "en-IN").lower()
        print("✅ You said:", cmd)
        if current_lang == "hi":
            for hindi, english in hindi_commands.items():
                if hindi in cmd:
                    return english
        return cmd
    except:
        speak("I didn't catch that.", lang=current_lang)
        return ""

# Default user name
user = "boss"

# Greet user
speak("Hello! I am your assistant. How can I help you?", lang="en")

# Main loop
while True:
    command = listen()

    # Language switching
    if "i will talk in hindi" in command or "speak in hindi" in command:
        speak("ठीक है, अब मैं हिंदी में समझूंगा।", lang="hi")
        current_lang = "hi"
        continue

    elif "i will talk in english" in command or "speak in english" in command:
        speak("Okay, I will now understand English.", lang="en")
        current_lang = "en"
        continue

    # English/Hindi command execution
    if "hello" in command:
        speak(f"Hello {user}, how can I help you?")

    elif "turn on fan" in command:
        speak("Fan is now turned ON")

    elif "turn off fan" in command:
        speak("Fan is now turned OFF")

    elif "what's the time" in command:
        now = datetime.now().strftime("%H:%M")
        speak(f"The current time is {now}")

    elif "what's the date" in command:
        today = datetime.now().strftime("%d %B %Y")
        speak(f"Today's date is {today}")

    elif "jarvis search" in command:
        query = command.replace("jarvis search", "").strip()
        if query:
            url = f"https://www.google.com/search?q={query}"
            webbrowser.open(url)
            speak(f"Here are results for {query}")
        else:
            speak("Please say what you want me to search")

    elif "search wikipedia for" in command:
        topic = command.replace("search wikipedia for", "").strip()
        if topic:
            url = f"https://en.wikipedia.org/wiki/{topic.replace(' ', '_')}"
            webbrowser.open(url)
            speak(f"Showing Wikipedia result for {topic}")
        else:
            speak("Please say what to search on Wikipedia")

    elif "tell me a joke" in command:
        joke = random.choice(jokes)
        speak(joke)

    elif "tell me a riddle" in command:
        riddle = random.choice(riddles)
        speak(riddle)

    elif "open youtube" in command:
        webbrowser.open("https://www.youtube.com")
        speak("Opening YouTube")

    elif "open whatsapp" in command:
        webbrowser.open("https://web.whatsapp.com")
        speak("Opening WhatsApp")

    elif "open facebook" in command:
        webbrowser.open("https://www.facebook.com")
        speak("Opening Facebook")

    elif "open instagram" in command:
        webbrowser.open("https://www.instagram.com")
        speak("Opening Instagram")

    elif "open twitter" in command:
        webbrowser.open("https://www.twitter.com")
        speak("Opening Twitter")

    elif "open amazon" in command:
        webbrowser.open("https://www.amazon.in")
        speak("Opening Amazon")

    elif "open flipkart" in command:
        webbrowser.open("https://www.flipkart.com")
        speak("Opening Flipkart")

    elif "open github" in command:
        webbrowser.open("https://www.github.com")
        speak("Opening GitHub")

    elif "open google" in command:
        webbrowser.open("https://www.google.com")
        speak("Opening Google")

    elif "open chrome" in command:
        speak("Opening Google Chrome")
        os.system("start chrome")

    elif "open code" in command or "open vs code" in command:
        speak("Opening Visual Studio Code")
        os.system("code")

    elif "open notepad" in command:
        speak("Opening Notepad")
        os.system("notepad")

    elif "close chrome" in command:
        speak("Closing Google Chrome")
        os.system("taskkill /im chrome.exe /f")

    elif "close code" in command or "close vs code" in command:
        speak("Closing Visual Studio Code")
        os.system("taskkill /im Code.exe /f")

    elif "close notepad" in command:
        speak("Closing Notepad")
        os.system("taskkill /im notepad.exe /f")

    elif "shutdown system" in command:
        speak("Shutting down the system. Goodbye!")
        if platform.system() == "Windows":
            os.system("shutdown /s /t 1")
        break

    elif "exit" in command or "bye" in command:
        speak(f"Goodbye, {user}. Powering down.")
        break

    else:
        speak("Sorry, I don't understand that command.")
