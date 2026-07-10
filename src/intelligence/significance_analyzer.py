from llm.client import LLMClient
from models import IntelligenceEvent
from utils.prompt_loader import PromptLoader


class SignificanceAnalyzer:

    def __init__(self):

        self.client = LLMClient()

    def analyze(self, event: IntelligenceEvent):

        evidence = ""

        for article in event.evidence:

            evidence += f"Title: {article.title}\n"

            evidence += f"Summary: {article.content}\n\n"

        template = PromptLoader.load(
            "significance_prompt.txt"
        )

        prompt = template.format(
            evidence=evidence
        )

        return self.client.generate(
            prompt
        ).strip()