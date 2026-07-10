from typing import List

from models import SentinelNews, IntelligenceEvent
from .matcher import CandidateMatcher


class EventBuilder:

    def __init__(self):

        self.matcher = CandidateMatcher()

    def build(self, news_items: List[SentinelNews]) -> List[IntelligenceEvent]:

        SIMILARITY_THRESHOLD = 3

        events = []

        for news in news_items:

            matched = False

            for event in events:

                score = self.matcher.similarity(
                    news,
                    event.evidence[0]
                )

                if score >= SIMILARITY_THRESHOLD:

                    event.evidence.append(news)

                    matched = True

                    break

            if not matched:

                new_event = IntelligenceEvent(

                    title="",

                    summary="",

                    evidence=[news],

                    tags=[],

                    keywords=[]

                )

                events.append(new_event)

        return events