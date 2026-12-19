# core/intent_parser.py

import re

# Whole-word patterns, checked in order: the first match wins. Matching whole
# words (not substrings) keeps "commute" from meaning MUTE and "immediate"
# from meaning MEDIA; UNMUTE is checked before MUTE.
NEGATION = re.compile(r"\b(?:don't|dont|do not|never)\b")

APPS = {
    "chrome": "chrome",
    "safari": "safari",
    "vscode": "vscode",
    "vs code": "vscode",
    "visual studio code": "vscode",
    "spotify": "spotify",
}
APP_PATTERN = re.compile(r"\b(" + "|".join(re.escape(a) for a in sorted(APPS, key=len, reverse=True)) + r")\b")

MODE_RULES = [
    (re.compile(r"\bcoding\b"), "SWITCH_MODE", "CODING"),
    (re.compile(r"\bmedia\b"), "SWITCH_MODE", "MEDIA"),
    (re.compile(r"\bfocus\b"), "SWITCH_MODE", "FOCUS"),
]

ACTION_RULES = [
    # ---- VOLUME ----
    (re.compile(r"\bunmute\b"), "UNMUTE", None),
    (re.compile(r"\bmute\b"), "MUTE", None),
    (re.compile(r"\b(?:increase|raise)\s+(?:the\s+)?(?:volume|sound)\b|\bvolume\s+up\b|\bturn\s+(?:it|the\s+volume|the\s+sound|volume|sound)\s+up\b|\bturn\s+up\s+(?:the\s+)?(?:volume|sound)\b|\blouder\b"), "VOLUME_UP", None),
    (re.compile(r"\b(?:decrease|lower|reduce)\s+(?:the\s+)?(?:volume|sound)\b|\bvolume\s+down\b|\bturn\s+(?:it|the\s+volume|the\s+sound|volume|sound)\s+down\b|\bturn\s+down\s+(?:the\s+)?(?:volume|sound)\b|\bquieter\b"), "VOLUME_DOWN", None),
    # ---- MEDIA ----
    (re.compile(r"\bnext\s+(?:song|track)\b|\bskip\b"), "NEXT_TRACK", None),
    (re.compile(r"\b(?:previous|last)\s+(?:song|track)\b"), "PREVIOUS_TRACK", None),
    (re.compile(r"\b(?:pause|stop)\b"), "PLAY_PAUSE", "PAUSE"),
    (re.compile(r"\b(?:play|resume)\b"), "PLAY_PAUSE", "PLAY"),
]


class IntentParser:
    def parse(self, text):
        """
        Takes raw text and returns:
        (intent, payload)
        """

        if text is None:
            return None, None

        text = text.lower().replace("’", "'")
        text = " ".join(re.findall(r"[a-z0-9']+", text))

        # "don't switch to coding" must not switch to coding.
        if NEGATION.search(text):
            return "NO_ACTION", text

        # ---- MODE SWITCHING ----
        for pattern, intent, payload in MODE_RULES:
            if pattern.search(text):
                return intent, payload

        # SYSTEM ACTIONS
        if re.search(r"\b(?:open|launch)\b", text):
            m = APP_PATTERN.search(text)
            if m:
                return "OPEN_APP", APPS[m.group(1)]

        for pattern, intent, payload in ACTION_RULES:
            if pattern.search(text):
                return intent, payload

        # ---- UNKNOWN ----
        return "UNKNOWN", text
