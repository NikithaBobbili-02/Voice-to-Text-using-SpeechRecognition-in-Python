import speech_recognition as sr

# Initialize recognizer
recognizer = sr.Recognizer()

# Use the default microphone as audio source
with sr.Microphone() as source:
    print("Please speak now...")

    # Adjust for ambient noise
    recognizer.adjust_for_ambient_noise(source)

    # Listen for the first phrase (you can adjust timeout)
    audio = recognizer.listen(source, timeout=10)

    try:
        # Convert speech to text using Google Web Speech API
        text = recognizer.recognize_google(audio)
        print("You said:", text)
    except sr.UnknownValueError:
        print("Sorry, could not understand audio")
    except sr.RequestError as e:
        print("Could not request results; {0}".format(e))
