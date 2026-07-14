from collectors.github_collector import GitHubCollector

from filtering.filtering_engine import FilteringEngine

from ranking.ranking_engine import RankingEngine

from event_builder.event_builder import EventBuilder

from event_enricher.event_enricher import EventEnricher

from reporting.markdown_generator import MarkdownGenerator

from delivery.whatsapp_sender import WhatsAppSender

from delivery.telegram_sender import TelegramSender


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

events = [
    enricher.enrich(event)
    for event in events
]

print()

generator = MarkdownGenerator()

generator.generate(
    events=events,
    collected=len(news),
    filtered=len(filtered),
    ranked=len(ranked),
)

print()

print("Report generated successfully.")

print("Location: reports/daily_summary.md")

print()

print("Sending WhatsApp report...")

WhatsAppSender().send()

print()

print("Sending Telegram report...")

TelegramSender().send()

print()

print("Project Sentinel pipeline completed successfully.")