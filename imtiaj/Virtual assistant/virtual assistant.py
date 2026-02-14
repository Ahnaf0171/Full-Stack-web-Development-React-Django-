import random
import os
import pyttsx3
import speech_recognition as sr # type: ignore


class Person:
    def __init__(self):
        self.name = ""
        self.favorite_color = ""
        self.location = ""


# Text-to-Speech Function
def engine_speak(audio_string):
    engine = pyttsx3.init()
    engine.say(audio_string)
    engine.runAndWait()
    print("Assistant: " + audio_string)


# Speech-to-Text Function
def record_audio(ask=""):
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        if ask:
            engine_speak(ask)
        print("Listening...")
        try:
            audio = recognizer.listen(source, timeout=5, phrase_time_limit=5)
            voice_data = recognizer.recognize_google(audio)
            print(f"You: {voice_data}")
            return voice_data.lower()
        except sr.UnknownValueError:
            engine_speak("Sorry, I didn't catch that. Could you repeat?")
            return record_audio(ask)
        except sr.RequestError:
            engine_speak("Sorry, my speech service is down.")
            return ""
        except Exception as e:
            engine_speak("An error occurred. Please try again.")
            return ""


# Main Functionality
def virtual_assistant():
    person = Person()

    # Ask for favorite color
    person.favorite_color = record_audio("What is your favorite color?")
    
    # Ask for location
    person.location = record_audio("Where are you from?")
    
    # Respond with summary
    if person.favorite_color and person.location:
        engine_speak(f"Your favorite color is {person.favorite_color} and you are from {person.location}.")
    else:
        engine_speak("I couldn't get all the details. Let's try again!")
        virtual_assistant()


if __name__ == "__main__":
    engine_speak("Hello! Let's get to know each other.")
    virtual_assistant()
