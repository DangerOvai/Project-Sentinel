import os
from pathlib import Path

import requests
import yaml
from dotenv import load_dotenv


class TelegramSender:

    def __init__(self):

        load_dotenv()

        self.bot_token = os.getenv("TELEGRAM_BOT_TOKEN")

        with open("config/telegram.yaml", "r", encoding="utf-8") as file:
            config = yaml.safe_load(file)

        self.chat_id = config["telegram"]["chat_id"]

    def send(self):

        report = Path(
            "reports/daily_summary.md"
        ).read_text(
            encoding="utf-8"
        )

        url = (
            f"https://api.telegram.org/bot"
            f"{self.bot_token}/sendMessage"
        )

        MAX_LENGTH = 4000

        chunks = []

        current = ""

        for line in report.splitlines(True):

            if len(current) + len(line) <= MAX_LENGTH:

                current += line

            else:

                chunks.append(current)

                current = line

        if current:

            chunks.append(current)

        total = len(chunks)

        for index, chunk in enumerate(chunks, start=1):

            message = (
                f"📡 Project Sentinel Daily Intelligence\n"
                f"Part {index}/{total}\n\n"
                f"{chunk}"
            )

            response = requests.post(

                url,

                json={
                    "chat_id": self.chat_id,
                    "text": message
                }

            )

            print(f"Chunk {index}: {response.status_code}")
            print(response.json())

            response.raise_for_status()

        print("Telegram report sent successfully.")