# Speech Recognition Voice Assistant

A small Python voice assistant that listens through a microphone, uses Google
Speech Recognition to transcribe speech, speaks responses with pyttsx3, and
opens a few websites.

## Run locally on Windows

    python -m venv .venv
    .\.venv\Scripts\Activate.ps1
    python -m pip install -r requirements.txt
    python app.py

The computer needs a working microphone and audio output. PyAudio may require
the matching prebuilt wheel on some Windows installations.

Run the command-classification tests with:

    python -m pytest

## Example commands

- Hello
- What is your name?
- What time is it?
- Open Google
- Open YouTube
- Open Gmail
- Exit

Google Speech Recognition requires an internet connection and sends recorded
audio to the recognition service. Do not use this demo for sensitive audio.
The project no longer depends on a machine-specific image path.
