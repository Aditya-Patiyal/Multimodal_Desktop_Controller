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
1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
   *(Note: Ensure all necessary libraries for audio and GUI interaction are installed)*

2. Run the application:
   ```bash
   python main.py
   ```
