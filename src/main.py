from collectors.github_collector import GitHubCollector
from collectors.arxiv_collector import ArxivCollector
from collectors.huggingface_collector import HuggingFaceCollector
from collectors.rss_collector import RSSCollector

from filtering.filtering_engine import FilteringEngine

collectors = [

    GitHubCollector(),
    ArxivCollector(),
    HuggingFaceCollector(),
    RSSCollector()

]

news = []

for collector in collectors:

    news.extend(
        collector.collect()
    )

print(f"Collected: {len(news)}")

engine = FilteringEngine()

filtered = engine.filter(news)

print(f"After Filtering: {len(filtered)}")