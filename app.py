"""A small microphone-driven voice assistant."""

from __future__ import annotations

import datetime
import webbrowser

import pyttsx3
import speech_recognition as sr

from command_utils import classify_command


URLS = {
    "open_google": "https://www.google.com",
    "open_youtube": "https://www.youtube.com",
    "open_pythongeeks": "https://pythongeeks.org",
    "open_gmail": "https://mail.google.com",
}


def speak(text: str) -> None:
    engine = pyttsx3.init()
    engine.say(text)
    engine.runAndWait()


def listen(recognizer: sr.Recognizer) -> str | None:
    try:
        with sr.Microphone() as microphone:
            print("Say something...")
            recognizer.adjust_for_ambient_noise(microphone, duration=0.3)
            audio = recognizer.listen(microphone, timeout=5, phrase_time_limit=8)
        return recognizer.recognize_google(audio).lower()
    except sr.WaitTimeoutError:
        print("No speech detected.")
    except sr.UnknownValueError:
        print("I could not understand that.")
    except sr.RequestError as error:
        print(f"Speech service error: {error}")
    except OSError as error:
        print(f"Microphone error: {error}")
    return None


def greeting_for_hour(hour: int | None = None) -> str:
    current_hour = datetime.datetime.now().hour if hour is None else hour
    if current_hour < 12:
        return "Good morning"
    if current_hour < 18:
        return "Good afternoon"
    return "Good evening"


def handle_command(command: str | None) -> bool:
    action = classify_command(command)
    if action == "exit":
        speak("Goodbye. Have a good day.")
        return False
    if action == "empty":
        return True
    if action == "greeting":
        speak("Hello. How can I help you?")
    elif action == "identity":
        speak("I am a small Python voice assistant.")
    elif action == "capabilities":
        speak("I can greet you, tell you the time, and open a few websites.")
    elif action in URLS:
        speak("Opening the website.")
        webbrowser.open(URLS[action])
    elif "time" in (command or "").lower():
        speak(datetime.datetime.now().strftime("The time is %I:%M %p."))
    else:
        speak("I did not recognize that command.")
    return True


def main() -> None:
    speak(f"Hello. {greeting_for_hour()}. How can I help you?")
    recognizer = sr.Recognizer()
    while handle_command(listen(recognizer)):
        pass


if __name__ == "__main__":
    main()
