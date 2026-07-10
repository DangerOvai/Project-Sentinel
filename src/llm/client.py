import os
from urllib import response
import yaml
import requests

from dotenv import load_dotenv


class LLMClient:

    def __init__(self):

        load_dotenv()

        self.api_key = os.getenv("OPENROUTER_API_KEY")

        self.config = self._load_config()

        self.base_url = "https://openrouter.ai/api/v1/chat/completions"

    def _load_config(self):

        with open("config/llm.yaml", "r", encoding="utf-8") as file:

            return yaml.safe_load(file)

    def generate(self, prompt: str):

        headers = {

            "Authorization": f"Bearer {self.api_key}",

            "Content-Type": "application/json"

        }

        payload = {

            "model": self.config["llm"]["model"],

            "messages": [

                {

                    "role": "user",

                    "content": prompt

                }

            ],

            "temperature": self.config["llm"]["temperature"],

            "max_tokens": self.config["llm"]["max_tokens"]

        }

        response = requests.post(

            self.base_url,

            headers=headers,

            json=payload

        )

        if response.status_code != 200:
            print("Status:", response.status_code)
            print(response.text)

        response.raise_for_status()

        return response.json()["choices"][0]["message"]["content"]