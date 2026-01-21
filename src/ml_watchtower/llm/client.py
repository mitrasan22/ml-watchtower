from typing import Callable


class LLMClient:
    """
    Generic LLM client wrapper.

    The model must be a callable:
        model(prompt: str) -> str
    """

    def __init__(self, model: Callable[[str], str]):
        self.model = model

    def generate(self, prompt: str) -> str:
        """
        Generate text from the provided model.
        """
        return self.model(prompt)
