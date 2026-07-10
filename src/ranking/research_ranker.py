class ResearchRanker:

    def score(self, news):

        if news.source == "arXiv":

            return 10

        return 3