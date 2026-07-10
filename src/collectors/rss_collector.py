import yaml
import feedparser

from models import SentinelNews


class RSSCollector:

    def __init__(self):

        with open(
            "config/rss_feeds.yaml",
            "r",
            encoding="utf-8"
        ) as file:

            self.config = yaml.safe_load(file)

    def collect(self):

        news = []

        feeds = self.config["rss"]["feeds"]

        for url in feeds:

            try:

                feed = feedparser.parse(url)

                for entry in feed.entries:

                    news.append(

                        SentinelNews(

                            title=entry.get(
                                "title",
                                "No title"
                            ),

                            url=entry.get(
                                "link",
                                ""
                            ),

                            author=entry.get(
                                "author",
                                "Unknown"
                            ),

                            published_at=entry.get(
                                "published",
                                ""
                            ),

                            category="Blog",

                            source=feed.feed.get(
                                "title",
                                "RSS"
                            ),

                            content=entry.get(
                                "summary",
                                "No description available."
                            )

                        )

                    )

            except Exception:

                continue

           

                news.append(

                    SentinelNews(

                        title=entry.get(
                            "title",
                            "No title"
                        ),

                        summary=entry.get(
                            "summary",
                            "No description available."
                        ),

                        url=entry.get(
                            "link",
                            ""
                        ),

                        source=feed.feed.get(
                            "title",
                            "RSS"
                        ),

                        published_at=entry.get(
                            "published",
                            ""
                        )

                    )

                )

        return news