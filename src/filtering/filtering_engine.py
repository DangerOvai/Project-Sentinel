from typing import List

from models import SentinelNews

from .duplicate_filter import DuplicateFilter
from .quality_filter import QualityFilter
from .announcement_filter import AnnouncementFilter


class FilteringEngine:

    def __init__(self):

        self.duplicate = DuplicateFilter()

        self.quality = QualityFilter()

        self.announcement = AnnouncementFilter()

    def filter(
        self,
        news: List[SentinelNews]
    ) -> List[SentinelNews]:

        news = self.duplicate.filter(news)

        news = self.quality.filter(news)

        news = self.announcement.filter(news)

        return news