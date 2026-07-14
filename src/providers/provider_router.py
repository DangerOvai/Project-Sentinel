from .openrouter_provider import OpenRouterProvider


class ProviderRouter:

    def __init__(self):
        self.provider = OpenRouterProvider()

    def generate(self, prompt: str):
        return self.provider.generate(prompt)