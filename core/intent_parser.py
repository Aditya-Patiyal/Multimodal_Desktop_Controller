# core/intent_parser.py

class IntentParser:
    def parse(self, text):
        """
        Takes raw text and returns:
        (intent, payload)
        """

        if text is None:
            return None, None

        text = text.lower()

        # ---- MODE SWITCHING ----
        if "coding" in text:
            return "SWITCH_MODE", "CODING"

        if "media" in text:
            return "SWITCH_MODE", "MEDIA"

        if "focus" in text:
            return "SWITCH_MODE", "FOCUS"

        # SYSTEM ACTIONS

        if "open" in text:
            for app in ["chrome", "safari", "vscode"]:
                if app in text:
                    return "OPEN_APP", app
        
        if "increase volume" in text or "volume up" in text:
            return "VOLUME_UP", None
        
        if "decrease volume" in text or "volume down" in text:
            return "VOLUME_DOWN", None
        
        if "mute" in text:
            return "MUTE", None
        
        if "play" in text or "pause" in text:
            return "PLAY_PAUSE", None

        # ---- UNKNOWN ----
        return "UNKNOWN", text
    