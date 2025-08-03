import speech_recognition as sr
import pyttsx3
import webbrowser
import os
import platform
import openai
import requests
import json
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import pywhatkit
import datetime
from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QLabel
from PyQt5.QtCore import Qt, QTimer, QPropertyAnimation, QEasingCurve
from PyQt5.QtGui import QFont, QColor, QPalette, QPainter, QBrush, QPen
import sys

class GlowingLabel(QLabel):
    def __init__(self, text):
        super().__init__(text)
        self.setFont(QFont("Segoe UI", 24, QFont.Bold))
        self.setStyleSheet("color: #00ffff;")
        self._glow_intensity = 0

        self.anim = QPropertyAnimation(self, b"glowIntensity")
        self.anim.setStartValue(0)
        self.anim.setEndValue(20)
        self.anim.setDuration(1500)
        self.anim.setEasingCurve(QEasingCurve.InOutQuad)
        self.anim.setLoopCount(-1)
        self.anim.start()

    def paintEvent(self, event):
        painter = QPainter(self)
        # Draw glow
        for i in range(10):
            alpha = max(0, 150 - i*15)
            color = QColor(0, 255, 255, alpha)
            pen = QPen(color)
            pen.setWidthF(self._glow_intensity / (i+1))
            painter.setPen(pen)
            painter.drawText(self.rect().adjusted(i, i, -i, -i), Qt.AlignCenter, self.text())
        # Draw normal text
        painter.setPen(QColor(0, 255, 255))
        painter.drawText(self.rect(), Qt.AlignCenter, self.text())

    def getGlowIntensity(self):
        return self._glow_intensity

    def setGlowIntensity(self, val):
        self._glow_intensity = val
        self.update()

    glowIntensity = property(getGlowIntensity, setGlowIntensity)

class JarvisWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowFlags(Qt.FramelessWindowHint | Qt.WindowStaysOnTopHint | Qt.Tool)
        self.setAttribute(Qt.WA_TranslucentBackground)
        self.setGeometry(100, 100, 600, 150)
        self.setStyleSheet("background-color: rgba(10, 10, 10, 180); border-radius: 15px;")

        layout = QVBoxLayout()
        self.label = GlowingLabel("JARVIS ONLINE")
        layout.addWidget(self.label)

        self.mic_indicator = QLabel("🎙 Listening...")
        self.mic_indicator.setFont(QFont("Segoe UI", 14))
        self.mic_indicator.setStyleSheet("color: #00ff99;")
        self.mic_indicator.setAlignment(Qt.AlignCenter)
        layout.addWidget(self.mic_indicator)

        self.setLayout(layout)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    jarvis_ui = JarvisWindow()
    jarvis_ui.show()
    sys.exit(app.exec_())


# --------- CONFIG ----------
openai.api_key = ""  # your OpenAI API key here
MEMORY_FILE = "memory.json"
from_email = "your_email@gmail.com"
from_password = "your_app_password"  # Gmail app password

engine = pyttsx3.init()
engine.setProperty('rate', 150)

# --------- MEMORY HANDLING ---------
def load_memory():
    try:
        with open(MEMORY_FILE, "r") as f:
            return json.load(f)
    except:
        return {
            "last_room_prompt": "",
            "last_weather_city": "your_city",
            "chat_history": [],
            "intelligence": {
                "learned_skills": [],
                "self_notes": [],
                "last_decision": "",
                "personality": "neutral"
            }
        }

def save_memory(memory):
    with open(MEMORY_FILE, "w") as f:
        json.dump(memory, f, indent=4)

memory = load_memory()

# --------- SPEECH FUNCTIONS ----------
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
        cmd = r.recognize_google(audio, language='en-IN').lower()  # Hinglish supported by specifying language
        print("✅ You said:", cmd)
        return cmd
    except:
        speak("I didn't catch that.")
        return ""

# --------- INTERNET FUNCTIONS ----------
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
            model="gpt-4",
            messages=[
                {"role": "system", "content": "You are a helpful assistant."},
                {"role": "user", "content": prompt}
            ]
        )
        return completion['choices'][0]['message']['content'].strip()
    except Exception as e:
        return f"ChatGPT error: {str(e)}"

# --------- DECISION MAKING ----------
def analyze_intent(user_input):
    try:
        decision_prompt = f"""
        You are JARVIS, an AI assistant. Given the user's instruction, determine the best action.
        User said: "{user_input}"
        
        Respond ONLY with a JSON like:
        {{
            "intent": "search",         
            "details": "open YouTube"  
        }}
        Possible intents: search, open_app, generate_image, shutdown, send_email, send_whatsapp, speak
        """
        completion = openai.ChatCompletion.create(
            model="gpt-4",
            messages=[{"role": "system", "content": "You're a helpful decision-making assistant."},
                      {"role": "user", "content": decision_prompt}]
        )
        reply = completion['choices'][0]['message']['content'].strip()
        decision = json.loads(reply)
        return decision
    except Exception as e:
        print("Decision analysis error:", e)
        return {"intent": "speak", "details": "Sorry, I couldn't decide what to do."}

# --------- EMAIL FUNCTION ----------
def send_email(to_email, subject, message):
    try:
        msg = MIMEMultipart()
        msg['From'] = from_email
        msg['To'] = to_email
        msg['Subject'] = subject
        msg.attach(MIMEText(message, 'plain'))

        server = smtplib.SMTP("smtp.gmail.com", 587)
        server.starttls()
        server.login(from_email, from_password)
        text = msg.as_string()
        server.sendmail(from_email, to_email, text)
        server.quit()
        speak("Email has been sent successfully.")
    except Exception as e:
        speak("Sorry, I couldn't send the email.")
        print("Email error:", e)

# --------- WHATSAPP FUNCTION ----------
def send_whatsapp_message(phone_number, message):
    try:
        now = datetime.datetime.now()
        hour = now.hour
        minute = now.minute + 2  # schedule 2 mins later
        if minute >= 60:
            minute -= 60
            hour += 1

        pywhatkit.sendwhatmsg(phone_number, message, hour, minute)
        speak(f"Sending your WhatsApp message to {phone_number}")
    except Exception as e:
        speak("Failed to send WhatsApp message.")
        print("WhatsApp error:", e)

# --------- IMAGE GENERATION PLACEHOLDER ---------
def generate_room_design(description):
    # Placeholder for future OpenAI DALL·E image generation integration
    speak(f"Creating a design based on: {description}")
    # You can add actual image generation here later
    memory["last_room_prompt"] = description
    save_memory(memory)

# --------- MAIN LOOP ----------
speak("Hello! I'm your intelligent internet-connected assistant. How can I help?")

while True:
    command = listen()

    if command == "":
        continue

    # Save chat history & update memory
    memory["chat_history"].append({"user": command})
    save_memory(memory)

    # Exit condition
    if "exit" in command or "bye" in command:
        speak("Goodbye! Powering down.")
        break

    # Predefined command shortcuts
    if "weather" in command:
        city = command.replace("weather", "").strip() or memory.get("last_weather_city", "your_city")
        weather_info = get_weather(city)
        speak(weather_info)
        memory["last_weather_city"] = city
        save_memory(memory)
        continue

    if "time" in command:
        now = datetime.datetime.now().strftime("%H:%M")
        speak(f"The time is {now}")
        continue

    if "date" in command:
        today = datetime.datetime.now().strftime("%d %B %Y")
        speak(f"Today is {today}")
        continue

    if "open youtube" in command:
        webbrowser.open("https://www.youtube.com")
        speak("Opening YouTube")
        continue

    if "open google" in command:
        webbrowser.open("https://www.google.com")
        speak("Opening Google")
        continue

    if "notepad" in command and "open" in command:
        os.system("notepad")
        speak("Opening Notepad")
        continue

    if "notepad" in command and "close" in command:
        os.system("taskkill /im notepad.exe /f")
        speak("Closing Notepad")
        continue

    if "shutdown system" in command:
        speak("Are you sure you want to shut down? Say yes or no.")
        confirmation = listen()
        if "yes" in confirmation:
            speak("Shutting down the system. Goodbye!")
            if platform.system() == "Windows":
                os.system("shutdown /s /t 1")
            break
        else:
            speak("Shutdown cancelled.")
        continue

    # Send Email flow
    if "send email" in command:
        speak("To whom should I send the email?")
        to_email = listen()
        to_email = to_email.replace(" ", "").replace("at", "@").replace("dot", ".")
        speak("What is the subject?")
        subject = listen()
        speak("What is the message?")
        message = listen()
        send_email(to_email, subject, message)
        continue

    # Send WhatsApp message flow
    if "send whatsapp" in command or "send whatsapp message" in command:
        speak("What is the phone number? Say it with country code.")
        phone_number = listen().replace(" ", "")
        if not phone_number.startswith("+"):
            phone_number = "+" + phone_number
        speak("What should I send?")
        message = listen()
        send_whatsapp_message(phone_number, message)
        continue

    # --- Else fallback to GPT decision making ---
    decision = analyze_intent(command)
    intent = decision.get("intent")
    details = decision.get("details", "")

    memory["intelligence"]["last_decision"] = f"{intent}: {details}"
    save_memory(memory)

    if intent == "search":
        google_search(details)
        speak(f"Searching for {details}")

    elif intent == "open_app":
        if "youtube" in details.lower():
            webbrowser.open("https://www.youtube.com")
            speak("Opening YouTube")
        elif "google" in details.lower():
            webbrowser.open("https://www.google.com")
            speak("Opening Google")
        elif "notepad" in details.lower():
            os.system("notepad")
            speak("Opening Notepad")
        else:
            speak(f"I couldn't open {details} yet.")

    elif intent == "generate_image":
        generate_room_design(details)

    elif intent == "shutdown":
        speak("Are you sure you want to shut down? Say yes or no.")
        confirm = listen()
        if "yes" in confirm:
            speak("Shutting down the system. Goodbye!")
            if platform.system() == "Windows":
                os.system("shutdown /s /t 1")
            break
        else:
            speak("Shutdown cancelled.")

    elif intent == "send_email":
        speak("To whom should I send the email?")
        to_email = listen()
        to_email = to_email.replace(" ", "").replace("at", "@").replace("dot", ".")
        speak("What is the subject?")
        subject = listen()
        speak("What is the message?")
        message = listen()
        send_email(to_email, subject, message)

    elif intent == "send_whatsapp":
        speak("What is the phone number? Say it with country code.")
        phone_number = listen().replace(" ", "")
        if not phone_number.startswith("+"):
            phone_number = "+" + phone_number
        speak("What should I send?")
        message = listen()
        send_whatsapp_message(phone_number, message)

    elif intent == "speak":
        speak(details)

    else:
        # fallback GPT reply
        gpt_response = get_gpt_response(command)
        speak(gpt_response)
