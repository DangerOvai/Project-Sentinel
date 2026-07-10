import re

from models import Keyword


class KeywordExtractor:

    STOP_WORDS = {
        "the", "this", "that", "with", "from", "into",
        "using", "used", "your", "their", "there",
        "have", "will", "been", "being", "over",
        "under", "about", "project", "repository",
        "system", "application", "software",
        "solution", "platform", "based", "build",
        "built", "development", "developed",
        "artificial", "intelligence",
        "agent", "agents",
        "model", "models",
        "open", "source",
        "tool", "tools",
        "framework"
    }

    HIGH_VALUE = {
        "openai",
        "anthropic",
        "claude",
        "gpt",
        "llama",
        "deepseek",
        "huggingface",
        "mistral",
        "gemini",
        "qwen"
    }

    def extract(self, text: str):

        text = text.lower()

        words = re.findall(r"[a-z0-9\-]+", text)

        keywords = []

        seen = set()

        for word in words:

            if len(word) < 4:
                continue

            if word in self.STOP_WORDS:
                continue

            if word in seen:
                continue

            seen.add(word)

            weight = 5 if word in self.HIGH_VALUE else 2

            keywords.append(
                Keyword(
                    text=word,
                    weight=weight
                )
            )

        return keywords