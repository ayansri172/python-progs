import speech_recognition as sr
import pyttsx3
from datetime import datetime
import webbrowser
import os 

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

# Set a default name (optional)
user = "Boss"


# ✅ MAIN LOOP
speak("Allow me to introduce myself, I am Jarvis. How can i help you?")
while True:
    command = listen()

    if "hello" in command:
        speak(f"Hello {user}, how can I help you?")

    elif "turn on fan" in command:
        speak("Fan is now turned ON")

    elif "turn off fan" in command:
        speak("Fan is now turned OFF")

    elif "what's the time" in command:
        now = datetime.now().strftime("%I:%M %p")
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

    elif "open google" in command:
        webbrowser.open("https://www.google.com")
        speak("Opening Google")

    elif "open notepad" in command:
        speak("Opening Notepad")
        os.system("notepad")

    
    elif "close notepad" in command:
        speak("Closing Notepad")
        os.system("taskkill /im notepad.exe /f")

    elif "open youtube" in command:
        webbrowser.open("https://www.youtube.com")
        speak("Opening YouTube")

    elif "open the song enemy" in command:
        webbrowser.open("https://www.youtube.com/watch?v=NXw097Fr2qs")
        speak(f"{user}opened song enemy")

    elif "play song" in command:
        song = command.replace("play song", "").strip()
        if song:
            speak(f"Playing {song} on YouTube")
            url = f"https://www.youtube.com/results?search_query={song.replace(' ', '+')}"
            webbrowser.open(url)
        else:
            speak("Please tell me the song name to play.")
        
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

    elif"open my coding" in command:
        webbrowser.open("https://www.w3schools.com/python/default.asp")
        speak(f"Opening coding {user}")

    elif "open github" in command:
        webbrowser.open("https://www.github.com")
        speak("Opening GitHub")

    elif "exit" in command or "bye" in command:
        speak(f"Goodbye, {user}. Powering down Phoenix.")
        break
    
    elif "jarvis who created you" in command:
        speak("I was created by ayan sir")