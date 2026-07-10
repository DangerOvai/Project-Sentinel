from models import IntelligenceEvent

from .title_generator import TitleGenerator
from .summary_generator import SummaryGenerator
from .tag_generator import TagGenerator

from intelligence.significance_analyzer import SignificanceAnalyzer
from intelligence.comparison_engine import ComparisonEngine
from intelligence.why_it_matters import WhyItMatters


class EventEnricher:

    def __init__(self):

        self.title_generator = TitleGenerator()

        self.summary_generator = SummaryGenerator()

        self.tag_generator = TagGenerator()

        self.significance_analyzer = SignificanceAnalyzer()

        self.comparison_engine = ComparisonEngine()

        self.why_it_matters = WhyItMatters()

    def enrich(self, event: IntelligenceEvent):

        event.title = self.title_generator.generate(event)

        event.summary = self.summary_generator.generate(event)

        event.tags = self.tag_generator.generate(event)

        event.significance = self.significance_analyzer.analyze(event)

        event.comparison = self.comparison_engine.compare(event)

        event.why_it_matters = self.why_it_matters.explain(event)

        return event