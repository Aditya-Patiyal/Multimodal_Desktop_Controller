# demo_voice.py — manual demo, not an automated test

from inputs.voice_input import VoiceInput

voice = VoiceInput()

try:
    while True:
        voice.listen_once()
except KeyboardInterrupt:
    print("\n[VOICE TEST] Exited cleanly")