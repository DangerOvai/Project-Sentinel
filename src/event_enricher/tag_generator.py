from event_builder.keyword_extractor import KeywordExtractor
from models import IntelligenceEvent


class TagGenerator:

    def __init__(self):

        self.extractor = KeywordExtractor()

    def generate(self, event: IntelligenceEvent):

        text = ""

        for article in event.evidence:

            text += article.title + " "

            text += article.content + " "

        keywords = self.extractor.extract(text)

        return [

            keyword.text

            for keyword in keywords[:5]

        ]