"""###################################################
Install necessary library or modules before running

pip install pyttsx3
pip install speechRecognition
pip install wikipedia
pip install pyautogui
pip install pyaudio

#######################################################"""

import pyttsx3 
import speech_recognition as sr
import datetime
import wikipedia 
import webbrowser
import os
import sys
import pyautogui 
import time
import random
import re



engine = pyttsx3.init('sapi5')
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[1].id)


def speak(audio):
    engine.say(audio)
    engine.runAndWait()

def wishMe():
    hour = int(datetime.datetime.now().hour)
    if hour>=0 and hour<12:
        speak("Good Morning!")

    elif hour>=12 and hour<16:
        speak("Good Afternoon!")   

    else:
        speak("Good Evening!")  

    speak(" Please tell me how may I help you")       

def takeCommand():

    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        r.pause_threshold = 1
        audio = r.listen(source)

    try:
        print("Recognizing...")    
        query = r.recognize_google(audio, language='en-in')
        print(f"User said: {query}\n")

    except Exception as e:
        # print(e)    
        print("Say that again please...")
        speak("Say that again please")  
        return "None"
    return query

def open_and_search_google(website, query):
    webbrowser.open(website)
    speak('Searching sir')
    time.sleep(1.7)
    pyautogui.hotkey('ctrl', 'e')
    pyautogui.typewrite(query)
    pyautogui.press('enter')

def open_and_search_youtube(website, query):
    webbrowser.open(website)
    speak('Searching sir')
    time.sleep(2)
    pyautogui.hotkey('/')
    pyautogui.typewrite(query)

    pyautogui.press('enter')

def tell_joke():
    jokes = [

        "What do you call a fish with no eyes? Fsh!",
        "Why did the scarecrow win an award? Because he was outstanding in his field!",
        "What do you call a lazy kangaroo? A pouch potato!",
        "I wish I had enough money to buy an elephant. What on earth do you need an elephant for? I don't. I just need the money",
        "I was going to tell you a joke about boxing but I forgot the punch line",
        "I'm not a fan of spring cleaning. Let's be honest, I'm not into summer, fall, or winter cleaning either",
        "Why did the egg hide? It was a little chicken",
        "What did the dirt say to the rain? If you keep this up, my name will be mud!",
        "Why couldn't the sunflower ride its bike? It lost its petals.",
        "What's an egg's favorite vacation spot? New Yolk City.",
        "What kind of candy do astronauts like? Mars bars.",
        "I wanted to buy some camo pants but couldn't find any.",
    ]
    joke = random.choice(jokes)
    print(joke)
    speak(joke)

TIMEOUT = 10

if __name__ == "__main__":
  wishMe()
  last_interaction_time = time.time()

  try:
    while True:
     
         query = takeCommand().lower()
         time.sleep(TIMEOUT)
         last_interaction_time = time.time()

         if time.time() - last_interaction_time > TIMEOUT:
                speak("No interaction for too long. Exiting the program.")
                sys.exit()
        
         elif 'wikipedia' in query or 'wiki' in query or 'search on wikipedia' in query:
            speak('Searching Wikipedia...')
            query = query.replace("wikipedia", "").replace("wiki", "").replace("search on wikipedia", "").strip()
            results = wikipedia.summary(query, sentences=2)
            speak("According to Wikipedia")
            print(results)
            speak(results)
            speak('Anything else you want to know Sir')
         
         elif 'open code' in query:
            codePath = r"C:\Users\Harshit Mishra\AppData\Roaming\Microsoft\Windows\Start Menu\Programs\Visual Studio Code"
            os.startfile(codePath)
            speak("Opening Sir")

         elif 'open' in query:
            pattern = r'open (.*)'
            match = re.search(pattern, query)
            if match:
                 website = match.group(1)
                 if website:
                     webbrowser.open(website+".com")
                     speak('Opening Sir')
                 else:
                     speak("sorry sir") 
                     
         elif 'search on youtube' in query:
            query = query.replace("search on youtube", "")
            open_and_search_youtube("https://www.youtube.com", query)

         elif 'search on google' in query or 'search on the web for' in query or 'on google' in query:
            query = query.replace("search on the web for", "")
            query = query.replace("search on google", "")
            query = query.replace("on google", "")
            open_and_search_google("https://www.google.com", query)
        
         elif 'lets shop' in query or 'do shopping' in query or 'shopping' in query:
            webbrowser.open("amazon.com")
            speak("Ok Sir")

         elif 'tell me a joke' in query or 'a joke' in query:
            tell_joke()
            speak('Hope this will make you laugh') 

         elif 'play music' in query:
            music_dir = r'C:\Users\Harshit Mishra\Music'
            songs = [file for file in os.listdir(music_dir) if file.endswith(('.mp3', '.wav', '.flac'))]
            speak("Playing Music Sir")

            if songs:
               print("Available songs:")
               for i, song in enumerate(songs):
                 print(f"{i + 1}. {song}")
               os.startfile(os.path.join(music_dir, songs[0]))
            else:
               print("No music files found in the specified directory.")

         elif 'the time' in query or 'time' in query:
            strTime = datetime.datetime.now().strftime("%H:%M:%S")    
            speak(f"Sir, the time is {strTime}")
            print(f"Sir, the time is {strTime}")
            speak("Anything else Sir")

         elif 'bye' in query or 'exit' in query or 'goodbye' in query or 'see you later' in query or 'quit' in query or 'go to sleep mode' in query:
            speak("Going to sleep mode Sir")
            sys.exit()

  except Exception as e:
        print(e)
        print("An error occurred. Exiting...")
        speak("An error occurred. Exiting")
        sys.exit()