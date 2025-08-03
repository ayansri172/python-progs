import tkinter as tk
from tkinter import filedialog, messagebox

# Create the main app window
root = tk.Tk()
root.title("Simple Notes App")
root.geometry("600x400")

# Text area for the note
text_area = tk.Text(root, wrap='word', font=("Arial", 12))
text_area.pack(expand=1, fill='both')

# File operations
def save_note():
    file_path = filedialog.asksaveasfilename(defaultextension=".txt",
                                             filetypes=[("Text Files", "*.txt")])
    if file_path:
        with open(file_path, 'w') as file:
            file.write(text_area.get(1.0, tk.END))
        messagebox.showinfo("Saved", "Note saved successfully!")

def open_note():
    file_path = filedialog.askopenfilename(filetypes=[("Text Files", "*.txt")])
    if file_path:
        with open(file_path, 'r') as file:
            content = file.read()
        text_area.delete(1.0, tk.END)
        text_area.insert(tk.END, content)

def clear_note():
    if messagebox.askyesno("Clear", "Are you sure you want to clear the note?"):
        text_area.delete(1.0, tk.END)

# Buttons
button_frame = tk.Frame(root)
button_frame.pack(fill='x')

btn_open = tk.Button(button_frame, text="Open", command=open_note)
btn_open.pack(side='left', padx=10, pady=5)

btn_save = tk.Button(button_frame, text="Save", command=save_note)
btn_save.pack(side='left', padx=10)

btn_clear = tk.Button(button_frame, text="Clear", command=clear_note)
btn_clear.pack(side='left', padx=10)

btn_quit = tk.Button(button_frame, text="Quit", command=root.quit)
btn_quit.pack(side='right', padx=10)

# Run the app
root.mainloop()
