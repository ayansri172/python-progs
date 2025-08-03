from flask import Flask, request, jsonify
import webbrowser
import os
from datetime import datetime
import pyttsx3

app = Flask(__name__)
engine = pyttsx3.init()
engine.setProperty('rate', 150)

def speak(text):
    engine.say(text)
    engine.runAndWait()

@app.route('/process', methods=['POST'])
def process():
    data = request.json
    command = data.get('command', '').lower()

    if "hello" in command:
        response = "Hello Boss, how can I help you?"
        speak(response)

    elif "time" in command:
        now = datetime.now().strftime("%H:%M")
        response = f"The time is {now}"
        speak(response)

    elif "date" in command:
        today = datetime.now().strftime("%d %B %Y")
        response = f"Today's date is {today}"
        speak(response)

    elif "play song" in command:
        song = command.replace("play song", "").strip()
        url = f"https://www.youtube.com/results?search_query={song}"
        webbrowser.open(url)
        response = f"Playing {song} on YouTube"
        speak(response)

    elif "open notepad" in command:
        os.system("notepad")
        response = "Opening Notepad"
        speak(response)

    elif "exit" in command or "bye" in command:
        response = "Goodbye Boss, shutting down."
        speak(response)

    else:
        response = "Sorry, I didn't understand that."
        speak(response)

    return jsonify({"response": response})

if __name__ == '__main__':
    app.run(debug=True)
