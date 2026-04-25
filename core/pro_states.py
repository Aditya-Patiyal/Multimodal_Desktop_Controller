# core/pro_states.py
from enum import Enum, auto

class ProState(Enum):
    IDLE = auto()        # Pro not active, no window
    ACTIVATING = auto()  # Window just opened
    LISTENING = auto()   # Actively listening to user
    THINKING = auto()    # Parsing intent
    ACTING = auto()      # Executing command
    DONE = auto()        # Task completed
    EXITING = auto()     # Graceful shutdown
    