jimport pyttsx3
import webbrowser
import openai

def say(text):
    engine = pyttsx3.init()  # Initialize the pyttsx3 engine
    engine.say(text)  # Make the engine say the text
    engine.runAndWait()  # Wait until speaking is finished


import speech_recognition as sr


def takeCommand():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        r.pause_threshold = 1
        audio = r.listen(source)
        try:
             query =r.recognize_google(audio, language="en-in")
             print(f"user said: {query}")
             return query
        except Exception as e:
            return "Some Error Occurred. Sorry from Jarvis"


if __name__ == "__main__":
    print("PyCharm")
    say("Hello, I am Jarvis A.I.")
    while True:
        print("Listening...")
        query = takeCommand()
        sites = [
            {"name": "Google", "url": "https://www.google.com"},
            {"name": "YouTube", "url": "https://www.youtube.com"},
            {"name": "Wikipedia", "url": "https://www.wikipedia.org"},
            {"name": "Reddit", "url": "https://www.reddit.com"},
            {"name": "GitHub", "url": "https://github.com"},
            {"name": "Stack Overflow", "url": "https://stackoverflow.com"},
            {"name": "Twitter", "url": "https://x.com"},
            {"name": "Instagram", "url": "https://www.instagram.com"},
            {"name": "LinkedIn", "url": "https://www.linkedin.com"},
            {"name": "Amazon", "url": "https://www.amazon.com"},
        ]

        for site in sites:
            if f"open {site['name']}".lower() in query.lower():
                say(f"Opening {site['name']} sir...")
                webbrowser.open(site['url'])

