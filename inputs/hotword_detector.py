class HotwordDetector:
    def __init__(self):
        self.variants = [
            "hey pro",
            "hey bro",
            "hey broo",
            "hey proo"
        ]

    def detect(self, text):
        if not text:
            return False

        text = text.lower()
        return any(v in text for v in self.variants)