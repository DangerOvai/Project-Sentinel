class CommunityRanker:

    def score(self, news):

        if news.source == "GitHub":

            return 8

        return 5