from .freshness_ranker import FreshnessRanker
from .importance_ranker import ImportanceRanker
from .research_ranker import ResearchRanker
from .community_ranker import CommunityRanker
from .open_source_ranker import OpenSourceRanker
from .relevance_ranker import RelevanceRanker


class RankingEngine:

    def __init__(self):

        self.freshness = FreshnessRanker()

        self.importance = ImportanceRanker()

        self.research = ResearchRanker()

        self.community = CommunityRanker()

        self.open_source = OpenSourceRanker()

        self.relevance = RelevanceRanker()

    def score(self, news):

        return (

            self.freshness.score(news)

            + self.importance.score(news)

            + self.research.score(news)

            + self.community.score(news)

            + self.open_source.score(news)

            + self.relevance.score(news)

        )

    def rank(self, news_list):

        ranked = sorted(

            news_list,

            key=self.score,

            reverse=True

        )

        return ranked