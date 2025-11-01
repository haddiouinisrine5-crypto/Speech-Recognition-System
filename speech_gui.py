import tkinter as tk
from tkinter import scrolledtext
import speech_recognition as sr
import mysql.connector
from threading import Thread

# === MySQL Configuration ===
db_config = {
    'user': 'root',
    'password': 'your_password',
    'host': 'localhost',
    'database': 'speech_db'
}

# === Save recognized text to MySQL ===
def save_to_db(text):
    conn = mysql.connector.connect(**db_config)
    cursor = conn.cursor()
    cursor.execute("INSERT INTO recognized_speech (text) VALUES (%s)", (text,))
    conn.commit()
    conn.close()

# === Retrieve latest 5 records ===
def get_latest_text():
    conn = mysql.connector.connect(**db_config)
    cursor = conn.cursor()
    cursor.execute("SELECT text FROM recognized_speech ORDER BY id DESC LIMIT 5")
    results = cursor.fetchall()
    conn.close()
    return '\n'.join([row[0] for row in results])

# === Speech Recognition ===
def recognize_speech():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        output_box.insert(tk.END, "Listening...\n")
        audio = r.listen(source)
    try:
        text = r.recognize_google(audio)
        output_box.insert(tk.END, f"Recognized: {text}\n")
        save_to_db(text)
    except sr.UnknownValueError:
        output_box.insert(tk.END, "Could not understand audio\n")
    except sr.RequestError as e:
        output_box.insert(tk.END, f"Could not request results; {e}\n")

# === GUI Setup ===
def start_recognition():
    Thread(target=recognize_speech).start()

root = tk.Tk()
root.title("Speech Recognition System")

tk.Label(root, text="Speech Recognition Output:").pack()
output_box = scrolledtext.ScrolledText(root, width=60, height=10)
output_box.pack()

tk.Button(root, text="Start Recognition", command=start_recognition).pack()

def show_db_results():
    output_box.insert(tk.END, "\n--- Latest DB Entries ---\n")
    output_box.insert(tk.END, get_latest_text() + '\n')

tk.Button(root, text="Show DB Results", command=show_db_results).pack()

root.mainloop()
