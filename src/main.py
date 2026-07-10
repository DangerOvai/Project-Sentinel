from collectors.github_collector import GitHubCollector

from filtering.filtering_engine import FilteringEngine

from ranking.ranking_engine import RankingEngine

from event_builder.event_builder import EventBuilder

from event_enricher.event_enricher import EventEnricher


collector = GitHubCollector()

news = collector.collect()

print(f"Collected: {len(news)}")


filtered = FilteringEngine().filter(news)

print(f"Filtered: {len(filtered)}")


ranked = RankingEngine().rank(filtered)

print(f"Ranked: {len(ranked)}")


builder = EventBuilder()

events = builder.build(ranked)

print(f"Events: {len(events)}")


enricher = EventEnricher()

print()

for index, event in enumerate(events[:5], start=1):

    enricher.enrich(event)

    print("=" * 80)

    print(f"EVENT {index}")

    print("=" * 80)

    print()

    print("TITLE")

    print(event.title)

    print()

    print("SUMMARY")

    print(event.summary)

    print()

    print("SIGNIFICANCE")

    print(event.significance)

    print()

    print("COMPARISON")

    print(event.comparison)

    print()

    print("WHY IT MATTERS")

    print(event.why_it_matters)

    print()

    print("TAGS")

    print(", ".join(event.tags))

    print()

    print("EVIDENCE")

    for article in event.evidence:

        print(f"- {article.title}")

    print()

if event.comparison:

    print("COMPARISON")

    print(event.comparison)

    print()