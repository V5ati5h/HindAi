class HindiAIAgent:
    def __init__(self, model, memory, rag=None):
        self.model = model
        self.memory = memory
        self.rag = rag

    def respond(self, user_input: str):
        memory_context = self.memory.get_context()

        rag_context = ""
        if self.rag:
            rag_context = self.rag.retrieve(user_input)

        prompt = f"""
नीचे बातचीत का इतिहास दिया गया है:
{memory_context}

अतिरिक्त संदर्भ:
{rag_context}

उपयोगकर्ता: {user_input}
एजेंट:"""

        reply = self.model.generate(prompt)
        self.memory.add(user_input, reply)
        return reply
