# main.py

from core.state_manager import StateManager
from core.mode_manager import ModeManager
from core.event_dispatcher import EventDispatcher
from utils.logger import log

def main():
    state = StateManager()
    mode_manager = ModeManager(state)
    
    dispatcher = EventDispatcher(state)
    dispatcher.start_hotkey_listener()

    log(f"Initial Mode: {state.current_mode}")

    while True:
        cmd = input("Enter mode (CODING / MEDIA / FOCUS / pause / exit): ").strip().upper()

        if cmd == "EXIT":
            log("Exiting program")
            break

        if cmd == "PAUSE":
            state.toggle_pause()
            status = "PAUSED" if state.is_paused else "RESUMED"
            log(f"System {status}")
            continue

        if mode_manager.switch_mode(cmd):
            log(f"Switched to {cmd}")
            log(f"Voice Enabled: {mode_manager.is_voice_enabled()}")
            log(f"Gesture Enabled: {mode_manager.is_gesture_enabled()}")
        else:
            log("Invalid mode entered")

if __name__ == "__main__":
    main()