from event_builder.keyword_extractor import KeywordExtractor
from models import SentinelNews


class CandidateMatcher:

    def __init__(self):

        self.extractor = KeywordExtractor()

    def similarity(self, first: SentinelNews, second: SentinelNews) -> int:

        first_text = f"{first.title} {first.content}"

        second_text = f"{second.title} {second.content}"

        first_keywords = self.extractor.extract(first_text)

        second_keywords = self.extractor.extract(second_text)

        second_lookup = {
            keyword.text: keyword.weight
            for keyword in second_keywords
        }

        score = 0

        for keyword in first_keywords:

            if keyword.text in second_lookup:

                score += min(
                    keyword.weight,
                    second_lookup[keyword.text]
                )

        return score