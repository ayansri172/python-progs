import tkinter as tk
from tkinter import filedialog
from pygame import mixer

# Initialize mixer
mixer.init()

# Main application window
root = tk.Tk()
root.title("Simple Music Player")
root.geometry("400x250")
root.resizable(False, False)

# Currently loaded track
current_track = tk.StringVar()
current_track.set("No track loaded")

# Functions
def load_file():
    filepath = filedialog.askopenfilename(filetypes=[("Audio Files", "*.mp3 *.wav")])
    if filepath:
        current_track.set(filepath.split("/")[-1])
        mixer.music.load(filepath)

def play_music():
    mixer.music.play()

def pause_music():
    mixer.music.pause()

def resume_music():
    mixer.music.unpause()

def stop_music():
    mixer.music.stop()

# UI Components
tk.Label(root, text="Now Playing:", font=("Arial", 12)).pack(pady=10)
track_label = tk.Label(root, textvariable=current_track, font=("Arial", 10), fg="blue")
track_label.pack()

# Control Buttons
controls = tk.Frame(root)
controls.pack(pady=20)

tk.Button(controls, text="Load", width=10, command=load_file).grid(row=0, column=0, padx=5)
tk.Button(controls, text="Play", width=10, command=play_music).grid(row=0, column=1, padx=5)
tk.Button(controls, text="Pause", width=10, command=pause_music).grid(row=1, column=0, padx=5, pady=5)
tk.Button(controls, text="Resume", width=10, command=resume_music).grid(row=1, column=1, padx=5, pady=5)
tk.Button(controls, text="Stop", width=10, command=stop_music).grid(row=2, column=0, columnspan=2, pady=5)

# Quit button
tk.Button(root, text="Quit", command=root.quit, width=10).pack(pady=10)

# Run the app
root.mainloop()
