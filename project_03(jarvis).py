import speech_recognition as  sr 
import webbrowser 
import pyttsx3

recognizer = sr.Recognizer()
engine = pyttsx3.init()

def speak(text):
    engine.say(text)
    engine.runAndWait()

if __name__ == "__main__":
    speak("hey , how can i help you ")
    while True:
        with sr.Microphone() as source:
            print("Listening...")
            audio = recognizer.listen(source)

            print("Recognizing...")
            try:
                command = recognizer.recognize_google(audio).lower()
                print(f"You said: {command}")
                if command.lower() == "jarvis":
                    pass

                    speak("yes, how can i assist you")
                    print("jarvis active...")
                   
                
                    print("Listening for your command...")
                    audio2 = recognizer.listen(source)
                    command2 = recognizer.recognize_google(audio2).lower()
                    print(f"Command: {command2}")
                    command2 = command2.replace("jarvis", "").strip()
                    if "open youtube" in command2:
                        speak("Opening YouTube")
                        webbrowser.open("https://www.youtube.com")
                    elif "open google" in command2:
                        speak("Opening Google")
                        webbrowser.open("https://www.google.com")
                    elif "open stackoverflow" in command2:
                        speak("Opening Stack Overflow")
                        webbrowser.open("https://stackoverflow.com")
                    elif "exit" in command2 or "quit" in command2:
                        speak("Goodbye!")
                        break
                    else:
                        speak("Sorry, I didn't understand that command.")
            except sr.UnknownValueError:
                print("Sorry, I did not catch that.")
            
            except sr.RequestError as e:
                print(f"Could not request results; {e}")






