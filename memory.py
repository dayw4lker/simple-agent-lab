from dataclasses import dataclass, field

@dataclass
class Message:
    role: str
    content: str

@dataclass
class Memory:
    messages: list[Message] =field(default_factory=list)
    def add(self, role: str, content: str) -> None: self.messages.append(Message(role=role,content=content))
    def recent(self, limit: int = 6) -> list[Message]:
        return self.messages[-limit:]
