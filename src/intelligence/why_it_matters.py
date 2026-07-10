from llm.client import LLMClient
from models import IntelligenceEvent
from utils.prompt_loader import PromptLoader


class WhyItMatters:

    def __init__(self):

        self.client = LLMClient()

    def explain(self, event: IntelligenceEvent):

        evidence = ""

        for article in event.evidence:

            evidence += f"Title: {article.title}\n"

            evidence += f"Summary: {article.content}\n\n"

        template = PromptLoader.load(
            "why_it_matters_prompt.txt"
        )

        prompt = template.format(
            evidence=evidence
        )

        return self.client.generate(
            prompt
        ).strip()