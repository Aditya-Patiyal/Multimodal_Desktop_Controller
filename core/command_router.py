# core/command_router.py

from utils.logger import log
from actions.system_actions import SystemActions

class CommandRouter:
    def __init__(self, state_manager, mode_manager):
        self.state = state_manager
        self.mode_manager = mode_manager

    def handle(self, intent, payload):
        if intent == "SWITCH_MODE":
            success = self.mode_manager.switch_mode(payload)
            if success:
                log(f"[ROUTER] Mode switched to {payload}")
            else:
                log("[ROUTER] Invalid mode")


        elif intent == "OPEN_APP":
            SystemActions.open_app(payload)
        
        elif intent == "VOLUME_UP":
            SystemActions.volume_up()
        
        elif intent == "VOLUME_DOWN":
            SystemActions.volume_down()
        
        elif intent == "MUTE":
            SystemActions.mute()

        elif intent == "UNMUTE":
            SystemActions.unmute()
        
        elif intent == "PLAY_PAUSE":
            SystemActions.play_pause(payload)

        elif intent == "NEXT_TRACK":
            SystemActions.next_track()

        elif intent == "PREVIOUS_TRACK":
            SystemActions.previous_track()

        elif intent == "NO_ACTION":
            log(f"[ROUTER] Negated command, nothing done: {payload}")

        else:
            log(f"[ROUTER] No action for intent: {intent}")