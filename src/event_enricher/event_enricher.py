from models import IntelligenceEvent

from .title_generator import TitleGenerator
from .summary_generator import SummaryGenerator
from .tag_generator import TagGenerator


class EventEnricher:

    def __init__(self):

        self.title_generator = TitleGenerator()

        self.summary_generator = SummaryGenerator()

        self.tag_generator = TagGenerator()

    def enrich(self, event: IntelligenceEvent):

        event.title = self.title_generator.generate(event)

        event.summary = self.summary_generator.generate(event)

        event.tags = self.tag_generator.generate(event)

        return event