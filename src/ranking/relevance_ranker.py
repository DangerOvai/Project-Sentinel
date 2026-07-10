class RelevanceRanker:

    KEYWORDS = [

        "llm",

        "agent",

        "ai",

        "reasoning",

        "open source",

        "research"

    ]

    def score(self, news):

        text = (
            news.title + " " + news.content
        ).lower()

        score = 0

        for keyword in self.KEYWORDS:

            if keyword in text:

                score += 2

        return min(score, 10)