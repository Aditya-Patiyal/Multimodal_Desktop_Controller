# actions/system_actions.py

import os
from utils.logger import log

class SystemActions:

    @staticmethod
    def open_app(app_name):
        apps = {
            "chrome": "Google Chrome",
            "safari": "Safari",
            "vscode": "Visual Studio Code"
        }

        app = apps.get(app_name.lower())
        if not app:
            log(f"[ACTION] Unknown app: {app_name}")
            return

        os.system(f'open -a "{app}"')
        log(f"[ACTION] Opened {app}")

    @staticmethod
    def volume_up():
        os.system("osascript -e 'set volume output volume (output volume of (get volume settings) + 10)'")
        log("[ACTION] Volume increased")

    @staticmethod
    def volume_down():
        os.system("osascript -e 'set volume output volume (output volume of (get volume settings) - 10)'")
        log("[ACTION] Volume decreased")

    @staticmethod
    def mute():
        os.system("osascript -e 'set volume output muted true'")
        log("[ACTION] Volume muted")

    @staticmethod
    def play_pause():
        os.system("osascript -e 'tell application \"Music\" to playpause'")
        log("[ACTION] Play/Pause media")