from llm.client import LLMClient
from models import IntelligenceEvent


class SummaryGenerator:

    def __init__(self):
        self.client = LLMClient()

    def generate(self, event: IntelligenceEvent):

        evidence = ""

        for article in event.evidence:
            evidence += f"Title: {article.title}\n"
            evidence += f"Summary: {article.content}\n\n"

        prompt = f"""
You are an AI Intelligence Analyst.

Write a concise intelligence summary.

STRICT RULES

1. Use ONLY the information present in the evidence.

2. Never invent:
- companies
- releases
- launches
- capabilities
- partnerships

3. Merge multiple evidence sources naturally if they describe the same topic.

4. Write 1–2 sentences.

5. Maximum 50 words.

6. Professional tone.

7. No markdown.

8. Output ONLY the summary.

Evidence:

{evidence}

Summary:
"""

        return self.client.generate(prompt).strip()