# voice_test.py

from inputs.voice_input import VoiceInput

voice = VoiceInput()

try:
    while True:
        voice.listen_once()
except KeyboardInterrupt:
    print("\n[VOICE TEST] Exited cleanly")