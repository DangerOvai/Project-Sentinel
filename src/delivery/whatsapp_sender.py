import os
from pathlib import Path

import requests
import yaml
from dotenv import load_dotenv


class WhatsAppSender:

    def __init__(self):

        load_dotenv()

        self.access_token = os.getenv("WHATSAPP_ACCESS_TOKEN")

        with open("config/whatsapp.yaml", "r", encoding="utf-8") as file:
            config = yaml.safe_load(file)

        print(config)
        print(config["whatsapp"])

        self.phone_number_id = config["whatsapp"]["phone_number_id"]
        self.recipient = config["whatsapp"]["recipient"]

    def send(self):

        report = Path(
            "reports/daily_summary.md"
        ).read_text(
            encoding="utf-8"
        )

        url = f"https://graph.facebook.com/v25.0/{self.phone_number_id}/messages"

        headers = {
            "Authorization": f"Bearer {self.access_token}",
            "Content-Type": "application/json"
        }

        payload = {
            "messaging_product": "whatsapp",
            "to": self.recipient,
            "type": "text",
            "text": {
                "body": report[:4000]
            }
        }

        response = requests.post(
            url,
            headers=headers,
            json=payload
        )

        if response.status_code != 200:
            print(response.status_code)
            print(response.text)

        print(response.status_code)
        print(response.json())

        response.raise_for_status()

        print("WhatsApp message sent successfully.")