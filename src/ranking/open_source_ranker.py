class OpenSourceRanker:

    def score(self, news):

        if news.source in [

            "GitHub",

            "HuggingFace"

        ]:

            return 10

        return 4