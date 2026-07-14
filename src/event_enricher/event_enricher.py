from intelligence.intelligence_generator import IntelligenceGenerator
from intelligence.intelligence_parser import IntelligenceParser


class EventEnricher:

    def __init__(self):

        self.generator = IntelligenceGenerator()

        self.parser = IntelligenceParser()

    def enrich(self, event):

        response = self.generator.generate(event)
        print("\n===== RAW LLM RESPONSE =====")
        print(response)
        print("============================\n")

        data = self.parser.parse(response)

        event.title = data["title"]

        event.summary = data["summary"]

        event.significance = data["significance"]

        event.comparison = data["comparison"]

        event.why_it_matters = data["why_it_matters"]

        event.tags = data["tags"]

        return event