# importing required modules
import os
import datetime
import pyttsx3
import speech_recognition as sr
import webbrowser
import sys

# create engine for text to speech
engine = pyttsx3.init()
engine.setProperty("rate", 175)

# speak function
def speak(text):
    print("Assistant:", text)
    engine.say(text)
    engine.runAndWait()

# taking command  
def take_command() -> str:
    listener = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        audio = listener.listen(source)
        try:
            command = listener.recognize_google(audio)
            command = command.lower().strip()
            print("You said:", command)
            return command
        except:
            return "" 

def run_assistant():
    command = take_command()
    if not command:
        return
    
    # Debugging: show exactly what was recognized (with quotes)
    print("DEBUG recognized command:", repr(command))

    # Time
    if "time" in command:
        time = datetime.datetime.now().strftime("%I:%M %p")
        speak(f"The current time is {time}")

    # Notepad (Windows)
    elif "notepad" in command:
        speak("Opening Notepad")
        os.system("notepad")

    # YouTube
    elif "youtube" in command:
        speak("Opening YouTube")
        webbrowser.open("https://youtube.com")

    # Google
    elif "open google" in command:
        speak("Opening Google")
        webbrowser.open("https://google.com")

    # Hey Siri search
    elif "hey siri" in command:
        query = command.replace("hey siri", "").strip()
        if "open google" in query:
            speak("Opening Google")
            webbrowser.open("https://google.com")
        elif query:
            url = f"https://www.google.com/search?q={query}"
            speak(f"Searching for {query}")
            webbrowser.open(url)
        else:
            speak("I am here to assist you")

    # Exit
    elif "bye" in command or "stop" in command or "exit" in command:
        speak("Okay, bye bye, see you soon.")
        sys.exit()

    # Fallback
    else:
        speak("I am here to assist you. Try saying 'open youtube', 'open notepad', or 'time'.")

# ---- MAIN ----
if __name__ == "__main__":
    speak("Hey hi, I am here to assist you. Ask me something like open YouTube, open Notepad, or time.") 
    while True:
        run_assistant()
