import pyttsx3
import speech_recognition as sr
import pyautogui
import time
import datetime
import wikipedia
import webbrowser
import os
import urllib.parse
import smtplib
import sounddevice as sd
import numpy as np

engine = pyttsx3.init('sapi5')
voices = engine.getProperty('voices')

try:
    if len(voices) > 1:
        engine.setProperty('voice', voices[1].id)
    else:
        engine.setProperty('voice', voices[0].id)
except Exception:
    pass

engine.setProperty('rate', 170)   
engine.setProperty('volume', 1.0)

email_dict = {"friend": "friend@example.com", "family": "family@example.com"}  

def speak(audio):
    """Prints and speaks the provided audio string with immediate terminal flushing."""
    print(f"Assistant: {audio}", flush=True)
    engine.say(audio)
    engine.runAndWait()

def wishMe():
    """Greets the user based on the current time and introduces the assistant in one sentence."""
    hour = datetime.datetime.now().hour
    if 0 <= hour < 12:
        greeting = "Good Morning!"
    elif 12 <= hour < 18:
        greeting = "Good Afternoon!"
    else:
        greeting = "Good Evening!"

    assistant_name = "Yash Assistant"

    full_greet = f"{greeting} I am {assistant_name}. Please tell me how may I help you"
    speak(full_greet)

def takecommand():
    r = sr.Recognizer()
    sample_rate = 16000
    duration = 5  
    
    try:
        print(f"Listening for {duration} seconds...")
 
        recording = sd.rec(int(duration * sample_rate), samplerate=sample_rate, channels=1, dtype='int16')
        sd.wait()  # Wait for recording to complete
        
        print("Recognizing...")
        
        audio_data = sr.AudioData(recording.tobytes(), sample_rate, 2) 
        
        query = r.recognize_google(audio_data, language='en-in')
        print(f"User said: {query}\n")

    except Exception as e:
 
        print("Say that again please...")
        return "None"
    return query

def sendEmail(to, content):
    try:
        server = smtplib.SMTP('smtp.gmail.com', 587)
        server.ehlo()
        server.starttls()
        
       
        gmail_user = 'jestonpatel9879@gmail.com' 
        gmail_pass = 'codesownway0707' 
        
        server.login(gmail_user, gmail_pass)
        server.sendmail(gmail_user, to, content)
        server.close()
    except Exception as e:
        print(f"Error in sendEmail: {e}")
        raise e

if __name__ == "__main__":
    wishMe()
    while True:
        query = takecommand().lower()

        if query == "none":
            continue

        if any(word in query for word in ["exit", "stop", "quit", "goodbye"]):
            speak("Goodbye! Have a nice day.")
            break

        if 'wikipedia' in query:
            speak('Searching Wikipedia...')
            query = query.replace("wikipedia", "").strip()
            try:
                results = wikipedia.summary(query, sentences=2)
                speak("According to Wikipedia")
                print(results)
                speak(results)
            except wikipedia.exceptions.DisambiguationError as e:
             
                speak(f"There are several options for {query}. Please be more specific.")
                print(f"Similar options: {e.options[:5]}")
            except wikipedia.exceptions.PageError:
              
                speak(f"Sorry, I could not find any information for {query} on Wikipedia.")
            except Exception as e:
                speak("An error occurred during the Wikipedia search.")
                print(e)

        elif 'open youtube' in query:
            webbrowser.open("youtube.com")

        elif 'open google' in query:
            webbrowser.open("google.com")

        elif 'play music' in query:
            music_url = "https://music.youtube.com/playlist?list=PLIL965-SXjbVEiWwe1l6RApWYDnbhc_Oz&si=g69JUw7JlEO2s0k2"
            webbrowser.open(music_url)
            time.sleep(5)
            pyautogui.press('space')

        elif 'the time' in query:
            strTime = datetime.datetime.now().strftime("%H:%M:%S")
            speak(f"Sir , the current time is {strTime}")

        elif 'open code' in query:
            codepath = "C:\\Users\\hetpa\\OneDrive\\Desktop\\Python Programs\\server.py"
            if os.path.exists(codepath):
                os.startfile(codepath)
            else:
                speak("Sorry, I could not find the code file path on this computer.")

        elif 'search google for' in query:
            search_query = query.replace('search google for', '').strip()
            webbrowser.open(f"https://www.google.com/search?q={urllib.parse.quote(search_query)}")

        elif 'search youtube for' in query:
            search_query = query.replace('search youtube for', '').strip()
            webbrowser.open(f"https://www.youtube.com/results?search_query={urllib.parse.quote(search_query)}")

        elif 'search in hindi for' in query:
            search_query = query.replace('search in hindi for', '').strip()
            webbrowser.open(f"https://www.google.com/search?hl=hi&q={urllib.parse.quote(search_query)}")

        elif 'search in gujarati for' in query:
            search_query = query.replace('search in gujarati for', '').strip()
            webbrowser.open(f"https://www.google.com/search?hl=gu&q={urllib.parse.quote(search_query)}")

        elif 'send email to' in query:
            try:
                speak("What should I say?")
                content = takecommand()
                speak("Who should I send it to? ")
                recipient = takecommand().lower()
                if recipient in email_dict:
                    to = email_dict[recipient]
                    sendEmail(to, content)
                    speak("Email has been sent!")
                else:
                    speak(f"Sorry, I couldn't find {recipient} in your email list.")
            except Exception as e:
                print(e)
                speak("Sorry, I am not able to send this email.")

        elif 'open notepad' in query:
            os.system("start notepad.exe")

        elif 'open calculator' in query:
            os.system("start calc.exe")

        elif 'open command prompt' in query:
            os.system("start cmd.exe")

        elif 'shutdown' in query:
            os.system("shutdown /s /t 1")

        elif 'restart' in query:
            os.system("shutdown /r /t 1")
