# demo_intent.py — manual demo, not an automated test

from core.intent_parser import IntentParser

parser = IntentParser()

tests = [
    "switch to coding mode",
    "go to media",
    "i want focus mode",
    "pause the system",
    "resume now",
    "open chrome please"
]

for t in tests:
    intent, payload = parser.parse(t)
    print(f"INPUT: {t}")
    print(f"INTENT: {intent}, PAYLOAD: {payload}")
    print("-" * 40)