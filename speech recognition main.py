import speech_recognition as sr
import pyttsx3
import webbrowser
import datetime
import matplotlib.pyplot as plt
import matplotlib.image as mpimg

img = mpimg.imread(r"C:\Selenophile\mic.webp")

plt.imshow(img)
plt.axis('off')
plt.show()

def speak(text):
    engine = pyttsx3.init()
    engine.say(text)
    engine.runAndWait()

def start():
    hour = int(datetime.datetime.now().hour)
    if hour >= 0 and hour < 12:
        wish = "Good Morning!"
    elif hour >= 12 and hour < 18:
        wish = "Good Afternoon!"
    else:
        wish = "Good Evening!"
    speak('Hello Dear,' + wish + ' I am your voice assistant. Please tell me how may I help you')
def listen():
    listener = sr.Recognizer()
    try:


        with sr.Microphone() as data_taker:
            print("Say Something")
            voice = listener.listen(data_taker)
            instruction = listener.recognize_google(voice)
            instruction = instruction.lower()
            return instruction
    except Exception as e:
        print("Error:", e)
        return None

def main():
    speak("Hello, how can I help you today?")
    while True:
        command = listen()
        if "hello" in command or "hi"in command or "hey" in command :
            speak("Hello! How are you? please tell me how may i help you")
        elif "what is your name" in command or "who are you" in command:
            speak("who am I ? I am your voice assistant.")
        elif 'what can you do for me' in command:
            speak('I can play songs, tell time, and help you go with wikipedia')
        elif 'open google' in command:
            speak('Yes! Opening Google')
            webbrowser.open('google.com')
        elif 'open youtube' in command:
            speak('OH Sure! Opening Youtube')
            webbrowser.open('http://youtube.com')
        elif 'open PythonGeeks' in command:
            speak('Yes assisting you in Opening PythonGeeks')
            webbrowser.open('http://pythongeeks.org')
        elif 'open gmail' in command:
            speak('Opening Gmail')
            webbrowser.open('http://gmail.com')
        elif "exit" in command or "shutdown" in command:


            speak("Goodbye! , untill we meet next time when i an assist you!")

            break

        else:
            speak('you said:')
            speak(cammand)
            speak('I am really sorry that I cannot assist you in that, can you repeat again')

if __name__ == "__main__":
    main()
\