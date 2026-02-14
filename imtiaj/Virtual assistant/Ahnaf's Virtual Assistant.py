import pyttsx3
import webbrowser
import wikipedia
import speech_recognition as sr
import datetime
import gtts
import playsound

def takeCommand():
    r = sr.Recognizer()

    with sr.Microphone() as source:
        print('Listening')
        r.pause_threshold = 1.0
        audio = r.listen(source)

        try:
            print("Recognizing")
            Query = r.recognize_google(audio, language='en-in')
            print("the command is printed=", Query)

        except Exception as e:
            print(e)
            print("Say that again sir")
            return "None"

        return Query

def there_exists(terms):
    for term in terms:
        if term in Take_query():
            return True

def speak(audio):
    engine = pyttsx3.init()
    voices = engine.getProperty('voices')
    engine.setProperty('voice', voices[0].id)
    engine.say(audio)
    engine.runAndWait()


def tellDay():
    day = datetime.datetime.today().weekday() + 1
    Day_dict = {1: 'Monday', 2: 'Tuesday',
                3: 'Wednesday', 4: 'Thursday',
                5: 'Friday', 6: 'Saturday',
                7: 'Sunday'}

    if day in Day_dict.keys():
        day_of_the_week = Day_dict[day]
        print(day_of_the_week)
        speak("The day is " + day_of_the_week)


def tellTime():
    current_time = datetime.datetime.now().strftime("%I:%M %p")
    speak("The current time is " + current_time)

def Take_query():

    while (True):
        query = takeCommand().lower()
        if "open google" in query:
            speak("Opening Google ")
            webbrowser.open("www.google.com")
            continue

        elif "which day it is" in query or "today's date" in query :
            tellDay()
            continue

        elif "tell me the time" in query or "time please" in query:
            tellTime()
            continue

        elif "bye" in query or "by"in query:
            speak("Bye. Sir ")
            exit()

        elif "from wikipedia" in query or "go to wikipedia" in query:
            speak("Checking the wikipedia ")
            query = query.replace("wikipedia", "")
            result = wikipedia.summary(query, sentences=4)
            speak("According to wikipedia")
            speak(result)

        elif "your name" in query or "name" in query:
            speak("I am Ahnaf's assitant")
        elif "i want to visit primacy infotech lmt" in query or "primacy infotech limited" in query:
            webbrowser.open("https://www.primacyinfotech.com/")
        elif "i want to visit primacy infotech lmt" in query or "primacy infotech limited" in query:
            webbrowser.open("https://www.primacyinfotech.com/")



if __name__ == '__main__':
    speak("Hello! How can I assist you today?")
    Take_query()