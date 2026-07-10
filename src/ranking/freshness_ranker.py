from datetime import datetime, timezone


class FreshnessRanker:

    def score(self, news):

        try:

            published = datetime.fromisoformat(
                news.published_at.replace("Z", "+00:00")
            )

            hours = (
                datetime.now(timezone.utc) - published
            ).total_seconds() / 3600

            if hours <= 24:
                return 10

            if hours <= 72:
                return 8

            if hours <= 168:
                return 5

            return 2

        except Exception:

            return 0