from llm.client import LLMClient
from models import SentinelNews


class SemanticMatcher:

    def __init__(self):

        self.client = LLMClient()

    def is_same_event(
        self,
        first: SentinelNews,
        second: SentinelNews
    ) -> bool:

        prompt = f"""
You are an AI Intelligence Analyst.

Determine whether these two repositories describe the SAME underlying AI event or topic.

Repository A

Title:
{first.title}

Summary:
{first.summary}

Repository B

Title:
{second.title}

Summary:
{second.summary}

Rules

1. Ignore repository names.

2. Focus on the underlying technology or capability.

3. SAME means they describe essentially the same technology, benchmark, framework, release, or research topic.

4. DIFFERENT means they solve different problems even if they both involve AI.

Respond with ONLY:

YES

or

NO
"""

        response = self.client.generate(prompt)

        return response.strip().upper() == "YES"