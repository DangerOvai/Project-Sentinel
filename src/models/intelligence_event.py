from dataclasses import dataclass, field
from typing import List
from .keyword import Keyword

from .sentinel_news import SentinelNews


@dataclass
class IntelligenceEvent:
    title: str
    summary: str
    evidence: List[SentinelNews] = field(default_factory=list)
    tags: List[str] = field(default_factory=list)
    keywords: List[Keyword] = field(default_factory=list)