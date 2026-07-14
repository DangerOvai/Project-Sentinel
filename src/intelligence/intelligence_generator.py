from pathlib import Path

from providers.provider_router import ProviderRouter


class IntelligenceGenerator:

    def __init__(self):

        self.client = ProviderRouter()

    def generate(self, event):

        evidence = ""

        for article in event.evidence:

            evidence += f"Title: {article.title}\n"
            evidence += f"Summary: {article.content}\n\n"

        template = Path(
            "prompts/intelligence_prompt.txt"
        ).read_text(
            encoding="utf-8"
        )

        prompt = template.replace(
            "{evidence}",
            evidence
        )

        return self.client.generate(prompt)