import requests
import yaml

from models import SentinelNews


class HuggingFaceCollector:

    BASE_URL = "https://huggingface.co/api/models"

    def __init__(self):

        with open(
            "config/huggingface_queries.yaml",
            "r",
            encoding="utf-8"
        ) as file:

            self.config = yaml.safe_load(file)

    def collect(self):

        news = []

        params = {

            "sort": self.config["huggingface"]["sort"],
            "direction": -1,
            "limit": self.config["huggingface"]["limit"]

        }

        response = requests.get(
            self.BASE_URL,
            params=params
        )

        response.raise_for_status()

        models = response.json()

        for model in models:

            news.append(

                SentinelNews(

                    title=model["id"],

                    url=f"https://huggingface.co/{model['id']}",

                    author=model.get("author", "Unknown"),

                    published_at=model.get("lastModified", ""),

                    category=model.get(
                        "pipeline_tag",
                        "Model"
                    ),

                    source="HuggingFace",

                    content=model.get(
                        "pipeline_tag",
                        "No description available."
                    )

                )

            )

        return news