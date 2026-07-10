from typing import List

from models import SentinelNews


class AnnouncementFilter:

    def filter(
        self,
        news: List[SentinelNews]
    ) -> List[SentinelNews]:

        return news