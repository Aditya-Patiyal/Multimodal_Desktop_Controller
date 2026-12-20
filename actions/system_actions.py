# actions/system_actions.py

import os
from utils.logger import log

class SystemActions:

    @staticmethod
    def open_app(app_name):
        apps = {
            "chrome": "Google Chrome",
            "safari": "Safari",
            "vscode": "Visual Studio Code",
            "spotify": "Spotify"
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
    def unmute():
        os.system("osascript -e 'set volume output muted false'")
        log("[ACTION] Volume unmuted")

    @staticmethod
    def play_pause(mode=None):
        # mode "PLAY" or "PAUSE" from the parser; None toggles.
        command = {"PLAY": "play", "PAUSE": "pause"}.get(mode, "playpause")
        os.system(f"osascript -e 'tell application \"Music\" to {command}'")
        log(f"[ACTION] Media {command}")

    @staticmethod
    def next_track():
        os.system("osascript -e 'tell application \"Music\" to next track'")
        log("[ACTION] Next track")

    @staticmethod
    def previous_track():
        os.system("osascript -e 'tell application \"Music\" to previous track'")
        log("[ACTION] Previous track")