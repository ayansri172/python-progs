import speech_recognition as sr
import pyttsx3
from datetime import datetime
import webbrowser
import os
import platform
import random
import tkinter as tk
from tkinter import scrolledtext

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

engine = pyttsx3.init()
engine.setProperty('rate', 150)
user = "Boss"

# GUI Setup
window = tk.Tk()
window.title("JARVIS Voice Assistant")
window.geometry("500x500")
window.config(bg="#222222")

label = tk.Label(window, text="🎙️ Press the button and speak", fg="white", bg="#222222", font=("Arial", 14))
label.pack(pady=10)

output_area = scrolledtext.ScrolledText(window, width=60, height=15, wrap=tk.WORD, font=("Arial", 10))
output_area.pack(pady=10)

def speak(text):
    output_area.insert(tk.END, "JARVIS: " + text + "\n")
    output_area.yview(tk.END)
    print("JARVIS:", text)
    engine.say(text)
    engine.runAndWait()

def listen():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        label.config(text="🎧 Listening...")
        audio = r.listen(source)
    try:
        cmd = r.recognize_google(audio).lower()
        label.config(text=f"✅ You said: {cmd}")
        output_area.insert(tk.END, "You: " + cmd + "\n")
        output_area.yview(tk.END)
        return cmd
    except:
        speak("I didn't catch that.")
        return ""

def handle_command(command):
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

    elif "open" in command:
        sites = {
            "youtube": "https://www.youtube.com",
            "whatsapp": "https://web.whatsapp.com",
            "facebook": "https://www.facebook.com",
            "instagram": "https://www.instagram.com",
            "twitter": "https://www.twitter.com",
            "amazon": "https://www.amazon.in",
            "flipkart": "https://www.flipkart.com",
            "google": "https://www.google.com",
            "github": "https://www.github.com",
        }
        for site in sites:
            if site in command:
                webbrowser.open(sites[site])
                speak(f"Opening {site.capitalize()}")
                return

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

    elif "exit" in command or "bye" in command:
        speak(f"Goodbye, {user}. Powering down JARVIS.")
        window.quit()

    else:
        speak("Sorry, I don't understand that command.")

def start_listening():
    command = listen()
    handle_command(command)

btn = tk.Button(window, text="🎤 Start Listening", command=start_listening, font=("Arial", 12), bg="#00AAFF", fg="white", padx=10, pady=5)
btn.pack(pady=20)

# Initial message
speak("Hello! I am your assistant. How can I help you?")

window.mainloop()
