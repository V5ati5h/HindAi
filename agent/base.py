from abc import ABC, abstractmethod

class BaseHindiModel(ABC):
    @abstractmethod
    def generate(self, prompt: str, max_new_tokens=150) -> str:
        pass
