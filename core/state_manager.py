# core/state_manager.py

class StateManager:
    def __init__(self):
        self.current_mode = "FOCUS"
        self.is_paused = False

    def set_mode(self, mode):
        self.current_mode = mode

    def pause(self):
        self.is_paused = True

    def resume(self):
        self.is_paused = False

    def toggle_pause(self):
        self.is_paused = not self.is_paused