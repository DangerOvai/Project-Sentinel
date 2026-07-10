import requests
import yaml
import feedparser

from models import SentinelNews


class ArxivCollector:

    BASE_URL = "https://export.arxiv.org/api/query"

    def __init__(self):

        with open(
            "config/arxiv_queries.yaml",
            "r",
            encoding="utf-8"
        ) as file:

            self.config = yaml.safe_load(file)

    def collect(self):

        news = []

        queries = self.config["arxiv"]["queries"]

        limit = self.config["arxiv"]["per_query"]

        for query in queries:

            url = (
                f"{self.BASE_URL}"
                f"?search_query={query}"
                f"&start=0"
                f"&max_results={limit}"
                "&sortBy=lastUpdatedDate"
                "&sortOrder=descending"
            )

            feed = feedparser.parse(requests.get(url).text)

            for entry in feed.entries:

                news.append(

                  SentinelNews(

                        title=entry.title,

                        url=entry.link,

                        author=", ".join(
                            author.name
                            for author in entry.authors
                        ),

                        published_at=entry.updated,

                        category="Research Paper",

                        source="arXiv",

                        content=entry.summary

                    )  

                )

        return news