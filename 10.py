import os
import sys
import json
import requests
import pyttsx3
import pyaudio
import webbrowser
import time
from vosk import Model, KaldiRecognizer

MODEL_PATH = "model2"
API_URL = "https://api.dictionaryapi.dev/api/v2/entries/en/"


class VoiceAssistant:
    def __init__(self):
        if not os.path.exists(MODEL_PATH):
            print(f"Error: Folder '{MODEL_PATH}' not found.")
            sys.exit(1)

        self.model = Model(MODEL_PATH)
        self.recognizer = KaldiRecognizer(self.model, 16000)

        self.current_data = None
        self.current_word = None


        self.p = pyaudio.PyAudio()
        self.stream = self.p.open(
            format=pyaudio.paInt16,
            channels=1,
            rate=16000,
            input=True,
            frames_per_buffer=8000
        )

    def speak(self, text):
        print(f"Assistant: {text}")
        self.stream.stop_stream()

        try:
            engine = pyttsx3.init()
            engine.setProperty('rate', 160)


            voices = engine.getProperty('voices')
            engine.setProperty('voice', voices[1].id)

            engine.say(text)
            engine.runAndWait()


            engine.stop()
            del engine

        except Exception as e:
            print(f"Error: {e}")

        time.sleep(0.1)
        self.stream.start_stream()

    def fetch_word_info(self, word):
        try:
            response = requests.get(f"{API_URL}{word}", timeout=5)
            if response.status_code == 200:
                self.current_data = response.json()[0]
                self.current_word = word
                self.speak(f"I found {word}. What would you like to know?")
            else:
                self.speak(f"I could not find the word {word}.")
        except:
            self.speak("Dictionary service is unavailable.")

    def handle_command(self, command):
        command = command.lower().strip()
        print(f"User heard: {command}")

        if "find" in command:
            word = command.split("find")[-1].strip()
            if word:
                self.fetch_word_info(word)
            else:
                self.speak("Please say a word after find.")

        elif "meaning" in command:
            if self.current_data:
                try:
                    df = self.current_data['meanings'][0]['definitions'][0]['definition']
                    self.speak(f"The meaning is: {df}")
                except:
                    self.speak("No definition found.")
            else:
                self.speak("Search for a word first.")

        elif "example" in command:
            if self.current_data:
                example = None
                for m in self.current_data.get('meanings', []):
                    for d in m.get('definitions', []):
                        if 'example' in d:
                            example = d['example']
                            break
                    if example: break

                if example:
                    self.speak(f"An example is: {example}")
                else:
                    self.speak("No example available for this word.")
            else:
                self.speak("Search for a word first.")

        elif "link" in command:
            if self.current_data:
                url = self.current_data.get('sourceUrls', [None])[0]
                if url:
                    webbrowser.open(url)
                    self.speak("Opening the dictionary link.")
            else:
                self.speak("No word selected.")

        elif "save" in command:
            if self.current_data:
                with open(f"{self.current_word}.json", "w", encoding="utf-8") as f:
                    json.dump(self.current_data, f, indent=4)
                self.speak("Information saved.")
            else:
                self.speak("Nothing to save.")

        elif "exit" in command or "stop" in command:
            self.speak("Goodbye!")
            return False

        return True

    def run(self):
        self.speak("Assistant is ready. Say 'find' and a word.")

        while True:
            try:
                data = self.stream.read(2000, exception_on_overflow=False)
                if self.recognizer.AcceptWaveform(data):
                    res = json.loads(self.recognizer.Result())
                    text = res.get("text", "")
                    if text:
                        if not self.handle_command(text):
                            break
            except Exception as e:
                print(f"Loop Error: {e}")
                break

        self.stream.stop_stream()
        self.stream.close()
        self.p.terminate()


if __name__ == "__main__":
    assistant = VoiceAssistant()
    assistant.run()