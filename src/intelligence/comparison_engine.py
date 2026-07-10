from llm.client import LLMClient
from models import IntelligenceEvent
from utils.prompt_loader import PromptLoader


class ComparisonEngine:

    def __init__(self):

        self.client = LLMClient()

    def compare(self, event: IntelligenceEvent):

        if len(event.evidence) < 2:

            return ""

        evidence = ""

        for article in event.evidence:

            evidence += f"Title: {article.title}\n"

            evidence += f"Summary: {article.content}\n\n"

        template = PromptLoader.load(
            "comparison_prompt.txt"
        )

        prompt = template.format(
            evidence=evidence
        )

        return self.client.generate(
            prompt
        ).strip()