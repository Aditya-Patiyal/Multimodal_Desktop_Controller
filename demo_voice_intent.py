# demo_voice_intent.py — manual demo, not an automated test

from core.state_manager import StateManager
from core.mode_manager import ModeManager
from core.intent_parser import IntentParser
from core.command_router import CommandRouter
from inputs.voice_input import VoiceInput
from utils.logger import log

state = StateManager()
mode_manager = ModeManager(state)
parser = IntentParser()
router = CommandRouter(state, mode_manager)
voice = VoiceInput()

log(f"Initial Mode: {state.current_mode}")

try:
    while True:
        text = voice.listen_once()
        intent, payload = parser.parse(text)
        log(f"[INTENT] {intent} → {payload}")
        router.handle(intent, payload)
except KeyboardInterrupt:
    log("Voice intent test exited cleanly")