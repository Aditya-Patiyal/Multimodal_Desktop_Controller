# core/event_dispatcher.py

from pynput import keyboard
from utils.logger import log

class EventDispatcher:
    def __init__(self, state_manager):
        self.state = state_manager
        self.listener = None

    def start_hotkey_listener(self):
        def on_press(key):
            try:
                # CTRL + SHIFT + P
                if key.char == 'p':
                    if self._ctrl_pressed and self._shift_pressed:
                        self.toggle_pause()
            except AttributeError:
                pass

            if key == keyboard.Key.ctrl_l or key == keyboard.Key.ctrl_r:
                self._ctrl_pressed = True
            if key == keyboard.Key.shift:
                self._shift_pressed = True

        def on_release(key):
            if key == keyboard.Key.ctrl_l or key == keyboard.Key.ctrl_r:
                self._ctrl_pressed = False
            if key == keyboard.Key.shift:
                self._shift_pressed = False

        self._ctrl_pressed = False
        self._shift_pressed = False

        self.listener = keyboard.Listener(
            on_press=on_press,
            on_release=on_release
        )
        self.listener.start()

        log("Hotkey CTRL + SHIFT + P registered (pynput)")

    def toggle_pause(self):
        self.state.toggle_pause()
        status = "PAUSED" if self.state.is_paused else "RESUMED"
        log(f"[HOTKEY] System {status}")