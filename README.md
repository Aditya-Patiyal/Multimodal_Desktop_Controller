# Multimodal Desktop Controller

A multimodal system to control your desktop using voice, gestures, and more.

## Features
- Voice command recognition and intent parsing.
- Hotword detection.
- Visual overlay for feedback.
- Input simulation (keyboard/mouse).

## Structure
- `main.py`: Entry point of the application.
- `core/`: Core logic and state management.
- `actions/`: Desktop interaction scripts.
- `inputs/`: Handlers for various input methods.
- `visual/`: UI and overlay components.
- `utils/`: Helper functions.

## Setup
1. Install the system packages for audio (PyAudio needs PortAudio) and for the overlay (Tkinter):
   - macOS (Homebrew): `brew install portaudio python-tk`
   - Debian/Ubuntu: `sudo apt install portaudio19-dev python3-tk python3-dev`
   - Windows: the PyAudio wheel bundles PortAudio; Tkinter ships with the python.org installer.

   Voice recognition uses Google's web speech API through SpeechRecognition, so it needs an internet connection. On macOS, allow microphone and Accessibility (for the hotkey) access for your terminal when asked.

2. Install the Python dependencies:
   ```bash
   pip install -r requirements.txt        # or requirements-dev.txt to also get pytest
   ```

3. Run the application:
   ```bash
   python main.py
   ```

## Tests and demos
- `python -m pytest` runs the automated tests in `tests/` (intent parsing and routing; no microphone needed).
- `demo_*.py` are manual demos that need a microphone or a display: `demo_voice.py`, `demo_voice_intent.py`, `demo_hotword_voice.py`, `demo_overlay.py`, `demo_intent.py`. Run them with `python demo_voice.py` and so on.

## License

[MIT](LICENSE) © 2026 Aditya Patiyal
