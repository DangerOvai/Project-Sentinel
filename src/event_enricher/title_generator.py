from llm.client import LLMClient

from models import IntelligenceEvent

from utils.prompt_loader import PromptLoader


class TitleGenerator:

    def __init__(self):

        self.client = LLMClient()

    def generate(self, event: IntelligenceEvent):

        evidence = ""

        for article in event.evidence:

            evidence += f"Title: {article.title}\n"

            evidence += f"Summary: {article.content}\n\n"

        template = PromptLoader.load("title_prompt.txt")
        
        print("Template length:", len(template))
        print("Evidence length:", len(evidence))

        prompt = template.format(
        evidence=evidence
        )

        print("Prompt length:", len(prompt))
        print(repr(prompt[:200]))

        print("Template:")
        print(template)

        print("=" * 50)

        print("Prompt:")
        print(prompt)

        print("=" * 50)

        print("Evidence:")
        print(evidence)

        return self.client.generate(prompt).strip()