# demo_hotword_voice.py — manual demo, not an automated test

from inputs.voice_input import VoiceInput
from inputs.hotword_detector import HotwordDetector
from core.intent_parser import IntentParser
from core.command_router import CommandRouter
from core.state_manager import StateManager
from core.mode_manager import ModeManager
from utils.logger import log

voice = VoiceInput()
hotword = HotwordDetector()
parser = IntentParser()

state = StateManager()
mode = ModeManager(state)
router = CommandRouter(state, mode)

log("System idle. Say 'Hey Pro' to activate.")

try:
    while True:
        text = voice.listen_once()

        if not text:
            continue

        if hotword.detect(text):
            # remove hotword words from sentence
            cleaned = text.lower()
            for variant in hotword.variants:
                cleaned = cleaned.replace(variant, "").strip()

            # CASE 1: command came with hotword
            if cleaned:
                intent, payload = parser.parse(cleaned)
                log(f"[INTENT] {intent} → {payload}")
                router.handle(intent, payload)

            # CASE 2: hotword only → listen again
            else:
                log("Listening for command...")
                command = voice.listen_once()
                intent, payload = parser.parse(command)
                log(f"[INTENT] {intent} → {payload}")
                router.handle(intent, payload)
except KeyboardInterrupt:
    log("Hotword test exited cleanly")