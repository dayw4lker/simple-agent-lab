from memory import Memory
from tools import calculate

SYSTEM_PROMPT = """
You are a simple assistant.
Be concise.
Use the calculate tool only when the user asks for maths.
If you do not need a tool, answer directly.
""".strip()

class SimpleAgent:
    def __init__(self) -> None:
        self.memory = Memory()
        self.max_turns = 3

    def decide(self, user_input: str) -> str:
        lowered = user_input.lower()
        if any(word in lowered for word in ["calculate", "math", "add", "subtract", "multiply", "divide"]):
            return "tool:calculate"
        return "answer"

    def answer_directly(self, user_input: str) -> str:
        return f"Direct answer: I received your message: '{user_input}'"

    def run(self, user_input: str) -> str:
        self.memory.add("user", user_input)
        action = self.decide(user_input)

        if action == "tool:calculate":
            expression = user_input.replace("calculate", "").strip()
            result = calculate(expression)
            self.memory.add("assistant", result)
            return result

        response = self.answer_directly(user_input)
        self.memory.add("assistant", response)
        return response