from typing import List

from models import SentinelNews


class DuplicateFilter:

    def filter(
        self,
        news: List[SentinelNews]
    ) -> List[SentinelNews]:

        unique = {}

        for item in news:

            key = item.url.strip().lower()

            if key not in unique:

                unique[key] = item

        return list(unique.values())