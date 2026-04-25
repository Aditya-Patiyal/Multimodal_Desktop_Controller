# inputs/voice_input.py

import speech_recognition as sr
from utils.logger import log

class VoiceInput:
    def __init__(self):
        self.recognizer = sr.Recognizer()
        self.microphone = sr.Microphone()

    def listen_once(self):
        with self.microphone as source:
            log("[VOICE] Listening...")
            self.recognizer.adjust_for_ambient_noise(source, duration=0.5)
            audio = self.recognizer.listen(source)

        try:
            text = self.recognizer.recognize_google(audio)
            log(f"[VOICE] recognized: {text}")
            return text.lower()

        except sr.UnknownValueError:
            log("[VOICE] Could not understand audio")
        except sr.RequestError as e:
            log(f"[VOICE] API error: {e}")

        return None