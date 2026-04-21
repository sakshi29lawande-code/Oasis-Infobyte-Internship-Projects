import streamlit as st
import pyttsx3
import speech_recognition as sr
import datetime
import wikipedia
import webbrowser

# Initialize TTS
engine = pyttsx3.init()

def speak(text):
    engine.say(text)
    engine.runAndWait()
    return text

# Voice Input (Button Based)
def take_command():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        st.info("Listening...")
        audio = r.listen(source)

    try:
        command = r.recognize_google(audio, language='en-in')
        st.success(f"You said: {command}")
        return command.lower()
    except:
        st.error("Sorry, could not understand")
        return ""

# Time
def tell_time():
    time = datetime.datetime.now().strftime("%H:%M")
    return speak(f"The time is {time}")

# Date
def tell_date():
    date = datetime.datetime.now().strftime("%d %B %Y")
    return speak(f"Today's date is {date}")

# Wikipedia
def search_wikipedia(query):
    try:
        result = wikipedia.summary(query, sentences=2)
        return speak(result)
    except:
        return speak("Sorry, no results found")

# ---------------- STREAMLIT UI ---------------- #

st.title("🎙️ Voice Assistant (Streamlit)")

st.write("Click button and give voice command OR type command")

# Text input option
command = st.text_input("Type your command:")

# Voice input button
if st.button("🎤 Speak"):
    command = take_command()

response = ""

if command:
    if "time" in command:
        response = tell_time()

    elif "date" in command:
        response = tell_date()

    elif "wikipedia" in command:
        st.write("Enter topic:")
        topic = st.text_input("Topic")
        if topic:
            response = search_wikipedia(topic)

    elif "open google" in command:
        webbrowser.open("https://www.google.com")
        response = "Opening Google"

    elif "open youtube" in command:
        webbrowser.open("https://www.youtube.com")
        response = "Opening YouTube"

    elif "exit" in command:
        response = "Stopping assistant"

    else:
        response = "Command not recognized"

# Show response
if response:
    st.success(response)