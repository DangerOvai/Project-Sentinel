import os
from typing import List

import requests
import yaml
from dotenv import load_dotenv

from models import SentinelNews


class GitHubCollector:

    def __init__(self):

        load_dotenv()

        self.base_url = "https://api.github.com"

        self.token = os.getenv("GITHUB_TOKEN")

        self.headers = {
            "Authorization": f"Bearer {self.token}",
            "Accept": "application/vnd.github+json",
        }

        self.config = self._load_config()

    def collect(self) -> List[SentinelNews]:

        news_items = []

        seen_urls = set()

        queries = self.config["github"]["queries"]

        for query in queries:

            repositories = self._fetch_repositories(query)

            for repository in repositories["items"]:

                repository_url = repository["html_url"]

                if repository_url in seen_urls:
                    continue

                seen_urls.add(repository_url)

                news = SentinelNews(

                title=repository["name"],

                url=repository["html_url"],

                author=repository["owner"]["login"],

                published_at=repository["updated_at"],

                category="Repository",

                source="GitHub",

                content=repository["description"] or "No description available."

            )

                news_items.append(news)

        return news_items

    def _fetch_repositories(self, query: str):

        per_query = self.config["github"]["per_query"]

        url = (
            f"{self.base_url}/search/repositories"
            f"?q={query}"
            "&sort=updated"
            "&order=desc"
            f"&per_page={per_query}"
        )

        response = requests.get(url, headers=self.headers)

        response.raise_for_status()

        return response.json()

    def _load_config(self):

        config_path = os.path.join(
            os.getcwd(),
            "config",
            "github_queries.yaml"
        )

        with open(config_path, "r", encoding="utf-8") as file:

            return yaml.safe_load(file)