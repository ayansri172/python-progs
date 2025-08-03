import speech_recognition as sr
import pyttsx3
import webbrowser
import os
import platform
import openai
import requests
from datetime import datetime
import json

openai.api_key = "" 

engine = pyttsx3.init()
engine.setProperty('rate', 150)

def speak(text):
    print("JARVIS:", text)
    engine.say(text)
    engine.runAndWait()

def listen():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("🎧 Listening...")
        audio = r.listen(source)
    try:
        cmd = r.recognize_google(audio).lower()
        print("✅ You said:", cmd)
        return cmd
    except:
        speak("I didn't catch that.")
        return ""

def get_weather(city="your_city"):
    try:
        url = f"https://wttr.in/{city}?format=3"
        response = requests.get(url)
        return response.text
    except:
        return "Sorry, I couldn't fetch the weather."

def google_search(query):
    url = f"https://www.google.com/search?q={query}"
    webbrowser.open(url)
    return f"Searching Google for {query}"

def get_gpt_response(prompt):
    try:
        completion = openai.ChatCompletion.create(
            model="gpt-4",  # or "gpt-3.5-turbo"
            messages=[
                {"role": "system", "content": "You are a helpful assistant."},
                {"role": "user", "content": prompt}
            ]
        )
        return completion['choices'][0]['message']['content'].strip()
    except Exception as e:
        return f"ChatGPT error: {str(e)}"

# MAIN LOOP
speak("Hello! I'm your internet-connected assistant. How can I help?")

while True:
    command = listen()

    if "exit" in command or "bye" in command:
        speak("Goodbye!")
        break

    elif "weather" in command:
        city = command.replace("weather", "").strip() or "your_city"
        weather_info = get_weather(city)
        speak(weather_info)

    elif "search google for" in command:
        query = command.replace("search google for", "").strip()
        response = google_search(query)
        speak(response)

    

    elif "time" in command:
        now = datetime.now().strftime("%H:%M")
        speak(f"The time is {now}")

    elif "date" in command:
        today = datetime.now().strftime("%d %B %Y")
        speak(f"Today is {today}")

    elif "open youtube" in command:
        webbrowser.open("https://www.youtube.com")
        speak("Opening YouTube")

    elif "open google" in command:
        webbrowser.open("https://www.google.com")
        speak("Opening Google")

    elif "notepad" in command and "open" in command:
        os.system("notepad")
        speak("Opening Notepad")

    elif "notepad" in command and "close" in command:
        os.system("taskkill /im notepad.exe /f")
        speak("Closing Notepad")

    elif "shutdown system" in command:
        speak("Are you sure you want to shut down?")
        confirmation = listen()
        if "yes" in confirmation:
            speak("Shutting down...")
            if platform.system() == "Windows":
                os.system("shutdown /s /t 1")
            break
        else:
            speak("Shutdown cancelled.")

    else:
        # Fallback to ChatGPT
        gpt_reply = get_gpt_response(command)
        speak(gpt_reply)
