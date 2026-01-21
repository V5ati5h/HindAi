from collections import deque

class ConversationMemory:
    def __init__(self, max_turns=20):
        self.history = deque(maxlen=max_turns)

    def add(self, user, bot):
        self.history.append({"user": user, "bot": bot})

    def get_context(self):
        formatted = ""
        for h in self.history:
            formatted += f"उपयोगकर्ता: {h['user']}\nएजेंट: {h['bot']}\n"
        return formatted
