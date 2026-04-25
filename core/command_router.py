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
        
        elif intent == "PLAY_PAUSE":
            SystemActions.play_pause()

        else:
            log(f"[ROUTER] No action for intent: {intent}")