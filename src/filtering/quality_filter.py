from typing import List

from models import SentinelNews


class QualityFilter:

    MIN_CONTENT_LENGTH = 30

    def filter(
        self,
        news: List[SentinelNews]
    ) -> List[SentinelNews]:

        filtered = []

        for item in news:

            if len(item.content.strip()) < self.MIN_CONTENT_LENGTH:
                continue

            filtered.append(item)

        return filtered