class ImportanceRanker:

    KEYWORDS = [

        "llm",
        "model",
        "agent",
        "reasoning",
        "research",
        "benchmark",
        "release",
        "paper"

    ]

    def score(self, news):

        text = (
            news.title + " " + news.content
        ).lower()

        score = 0

        for keyword in self.KEYWORDS:

            if keyword in text:

                score += 1

        return min(score, 10)