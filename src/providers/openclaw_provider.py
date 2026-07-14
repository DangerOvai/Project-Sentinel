import requests

from .provider import AIProvider


class OpenClawProvider(AIProvider):

    def __init__(self):
        self.url = "http://127.0.0.1:18789"

    def generate(self, prompt: str) -> str:

        response = requests.post(
            f"{self.url}/api/chat",
            json={
                "message": prompt
            },
            timeout=120
        )

        response.raise_for_status()

        data = response.json()

        return data["message"]