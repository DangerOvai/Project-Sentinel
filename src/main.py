from collectors.github_collector import GitHubCollector
from filtering.filtering_engine import FilteringEngine
from ranking.ranking_engine import RankingEngine

collector = GitHubCollector()

news = collector.collect()

filtered = FilteringEngine().filter(news)

ranked = RankingEngine().rank(filtered)

print(f"Collected: {len(news)}")
print(f"Filtered: {len(filtered)}")
print(f"Ranked: {len(ranked)}")

print()

for item in ranked[:10]:

    print(item.title)