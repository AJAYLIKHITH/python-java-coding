import speech_recognition as sr
import webbrowser
import os
import datetime
import google.generativeai as genai
import win32com.client
import tkinter as tk
from tkinter import ttk, font
import json
import random
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import nltk
nltk.download('punkt')
from PIL import Image, ImageTk

# Load intents from your JSON model
with open('intents.json', encoding='utf-8') as file:
    intents = json.load(file)

# Configure Gemini API
genai.configure(api_key="AIzaSyBIvSc6RwMzRyQ6dK3s6Bis0ELljnIK_gw")
model = genai.GenerativeModel('gemini-2.0-flash')

# Voice output
def speak(text):
    speaker = win32com.client.Dispatch("SAPI.SpVoice")
    speaker.Speak(text)

# Intent matcher
def match_intent(user_input):
    all_patterns = []
    tags = []

    for intent in intents["intents"]:
        for pattern in intent["patterns"]:
            all_patterns.append(pattern.lower())
            tags.append(intent["tag"])

    if not all_patterns:
        return None

    vectorizer = TfidfVectorizer()
    vectors = vectorizer.fit_transform(all_patterns + [user_input.lower()])
    sim = cosine_similarity(vectors[-1], vectors[:-1])
    max_index = sim.argmax()
    max_score = sim[0][max_index]

    if max_score > 0.5:
        matched_tag = tags[max_index]
        for intent in intents["intents"]:
            if intent["tag"] == matched_tag:
                return random.choice(intent["responses"])
    return None

# Voice input
def listen():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        update_ui("🎙️ Listening...", status=True)
        start_button.config(text="Listening...", state=tk.DISABLED)
        root.update()
        recognizer.pause_threshold = 1
        audio = recognizer.listen(source, phrase_time_limit=5)
        try:
            update_ui("⏳ Processing...", status=True)
            root.update()
            query = recognizer.recognize_google(audio, language='en-in')
            update_ui(query, user=True)
            return query.lower()
        except sr.UnknownValueError:
            update_ui("❌ Could not understand audio.", assistant=True)
            return ""
        except sr.RequestError as e:
            update_ui(f"⚠️ Request error: {e}", assistant=True)
            return ""
        finally:
            start_button.config(text="Start", state=tk.NORMAL)

# Command execution
def execute_command(query):
    global music_path
    response = match_intent(query)
    if response:
        update_ui(response, assistant=True)
        speak(response)
        if response == "Date and Time":
            execute_command("what is the current date")
            execute_command("what is the current time")
        return

    websites = {
        "youtube": "https://www.youtube.com", "google": "https://www.google.com",
        "wikipedia": "https://www.wikipedia.org", "instagram": "https://www.instagram.com",
        "linkedin": "https://www.linkedin.com", "gmail": "https://mail.google.com",
        "stackoverflow": "https://stackoverflow.com"
    }

    apps = {
        "notepad": "notepad.exe", "calculator": "calc.exe",
        "microsoft word": "WINWORD.EXE", "microsoft excel": "EXCEL.EXE",
        "powerpoint": "POWERPNT.EXE", "command prompt": "cmd.exe",
        "file explorer": "explorer.exe"
    }

    music_path = r"C:\Users\AJAYLIKHITH\Downloads\flute-traditional-v1-251387.mp3"

    for name, url in websites.items():
        if f"open {name}" in query:
            text = f"Opening {name} sir..."
            update_ui(text, assistant=True)
            speak(text)
            webbrowser.open(url)
            return

    for name, path in apps.items():
        if f"open {name}" in query:
            text = f"Launching {name} sir..."
            update_ui(text, assistant=True)
            speak(text)
            os.startfile(path)
            return

    if "play music" in query:
        update_ui("🎵 Playing music...", assistant=True)
        speak("Playing music...")
        os.startfile(music_path)
        return

    if "current time" in query:
        current_time = datetime.datetime.now().strftime("%I:%M %p")
        update_ui(f"⏰ The time is {current_time}", assistant=True)
        speak(f"The time is {current_time}")
        return

    if "current date" in query or "what day" in query:
        current_date = datetime.datetime.now().strftime("%A, %d %B %Y")
        update_ui(f"📅 Today is {current_date}", assistant=True)
        speak(f"Today is {current_date}")
        return

    try:
        response = model.generate_content(query)
        if response.text:
            update_ui(response.text.replace("*", ""), assistant=True)
            speak(response.text)
        else:
            update_ui("❌ Couldn't generate a response.", assistant=True)
            speak("I encountered an issue generating a response.")
    except Exception as e:
        update_ui(f"⚠️ Error: {e}", assistant=True)
        speak("An error occurred.")

# UI helpers
def update_ui(message, user=False, assistant=False, status=False):
    chat_frame.update_idletasks()
    if user:
        bubble = tk.Label(chat_frame, text=f"You: {message}", bg="#DCF8C6", fg="black",
                          anchor="w", justify="left", wraplength=300,
                          padx=10, pady=5, font=("Segoe UI", 11), relief="ridge")
        bubble.pack(padx=10, pady=5, anchor="e")
    elif assistant:
        bubble = tk.Label(chat_frame, text=f"Jarvis: {message}", bg="#E6F0FA", fg="#1E90FF",
                          anchor="w", justify="left", wraplength=300,
                          padx=10, pady=5, font=("Segoe UI", 11), relief="ridge")
        bubble.pack(padx=10, pady=5, anchor="w")
    elif status:
        bubble = tk.Label(chat_frame, text=message, bg="#FFF4E6", fg="#333333",
                          anchor="center", justify="center", wraplength=300,
                          padx=10, pady=5, font=("Segoe UI", 10, "italic"))
        bubble.pack(padx=10, pady=5, anchor="center")

    chat_canvas.update_idletasks()
    chat_canvas.yview_moveto(1.0)

def start_jarvis():
    update_ui("🧠 How can I assist you today?", assistant=True)
    speak("How can I assist you today?")
    query = listen()
    if query:
        execute_command(query)

def on_closing():
    speak("Goodbye sir...")
    root.destroy()

# GUI setup
root = tk.Tk()
root.title("Jarvis AI Assistant")
root.geometry("500x600")
root.configure(bg="#F9FAFB")

header_label = tk.Label(root, text="🤖 Jarvis AI Voice Assistant", font=("Segoe UI", 18, "bold"),
                        bg="#F9FAFB", fg="#1E90FF", pady=10)
header_label.pack()

chat_container = tk.Frame(root, bg="#F9FAFB")
chat_container.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)

chat_canvas = tk.Canvas(chat_container, bg="white", highlightthickness=0)
scrollbar = ttk.Scrollbar(chat_container, orient="vertical", command=chat_canvas.yview)
chat_frame = tk.Frame(chat_canvas, bg="white")

chat_frame.bind("<Configure>", lambda e: chat_canvas.configure(scrollregion=chat_canvas.bbox("all")))
chat_canvas.create_window((0, 0), window=chat_frame, anchor="nw")
chat_canvas.configure(yscrollcommand=scrollbar.set)

chat_canvas.pack(side="left", fill="both", expand=True)
scrollbar.pack(side="right", fill="y")

start_button = ttk.Button(root, text="Start", command=start_jarvis)
start_button.pack(pady=15)

root.protocol("WM_DELETE_WINDOW", on_closing)
update_ui("Hello! I am Jarvis, your personal assistant. Tap Start to begin.", assistant=True)
speak("Hello! I am Jarvis, your personal assistant.")
root.mainloop()
