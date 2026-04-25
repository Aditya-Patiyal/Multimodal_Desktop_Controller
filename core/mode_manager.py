# core/mode_manager.py

# Defines what each mode allows
MODES = {
    "CODING": {
        "voice": True,
        "gesture": False
    },
    "MEDIA": {
        "voice": False,
        "gesture": True
    },
    "FOCUS": {
        "voice": False,
        "gesture": False
    }
}


class ModeManager:
    def __init__(self, state_manager):
        self.state = state_manager

    def switch_mode(self, mode):
        if mode in MODES:
            self.state.set_mode(mode)
            return True
        return False

    def is_voice_enabled(self):
        return MODES[self.state.current_mode]["voice"]

    def is_gesture_enabled(self):
        return MODES[self.state.current_mode]["gesture"]