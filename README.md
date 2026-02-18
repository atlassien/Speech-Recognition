# Speech-Recognition
🎙 Python Voice Assistant

A simple Voice Assistant built using Python that can listen to voice commands and perform basic tasks like opening websites, greeting the user, and telling the time of day.

📌 Features

🎤 Voice recognition using microphone

🔊 Text-to-speech response

🌅 Time-based greeting (Morning / Afternoon / Evening)

🌐 Open websites:

Google

YouTube

PythonGeeks

Gmail

💬 Basic conversation responses

❌ Exit command support

🛠 Technologies Used

Python 3

SpeechRecognition

pyttsx3 (Text-to-Speech)

Webbrowser module

Datetime module

Matplotlib (for displaying microphone image)

📂 Project Structure
speech recognition.py
README.md

🚀 Installation
1️⃣ Install Python

Download Python from:
https://www.python.org/

2️⃣ Install Required Libraries

Open Command Prompt / Terminal and run:

pip install SpeechRecognition
pip install pyttsx3
pip install pyaudio
pip install matplotlib


⚠ If PyAudio gives installation error on Windows, install it using a precompiled wheel file.

▶ How to Run

Navigate to the project folder and run:

python "speech recognition.py"


Make sure your microphone is connected and working.

🧠 How It Works

speech_recognition listens to microphone input.

Google Speech API converts voice to text.

pyttsx3 converts text to speech.

webbrowser opens websites based on commands.

The program runs in a continuous loop until the user says exit or shutdown.

🎤 Example Commands

You can say:

"Hello"

"What is your name?"

"Open Google"

"Open YouTube"

"Open Gmail"

"Exit"

📸 Application Behavior

Displays a microphone image when started.

Greets the user.

Waits for voice commands.

Responds using voice output.
