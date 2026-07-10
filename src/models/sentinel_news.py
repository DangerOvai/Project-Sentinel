from dataclasses import dataclass


@dataclass
class SentinelNews:

    title: str

    url: str

    author: str

    published_at: str

    category: str

    source: str

    content: str