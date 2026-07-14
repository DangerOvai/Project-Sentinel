from llm.client import LLMClient
from .provider import AIProvider


class OpenRouterProvider(AIProvider):

    def __init__(self):
        self.client = LLMClient()

    def generate(self, prompt: str) -> str:
        return self.client.generate(prompt)