import speech_recognition as sr

def listen_voice():
    r = sr.Recognizer()

    with sr.Microphone() as source:
        print("Speak something...")
        audio = r.listen(source)

    try:
        text = r.recognize_google(audio)
        text = text.lower()
        print("You said:", text)
        return text

    except:
        print("Could not understand voice")
        return ""