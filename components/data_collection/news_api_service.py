import os
import requests
from typing import List, Optional
from models.article import Article
from components.part5_oop.base_service import BaseService

class NewsAPIService(BaseService):
    BASE_URL = "https://newsapi.org/v2/top-headlines"

    def __init__(self, api_key: Optional[str] = None):
        super().__init__("News API Service")
        self.api_key = api_key or os.getenv("NEWS_API_KEY")
        if not self.api_key:
            raise ValueError("NEWS_API_KEY is missing. Please add it to your .env file.")

    def fetch_articles(
        self,
        category: str = "technology",
        country: str = "us",
        page_size: int = 10,
        source: Optional[str] = None,
        **kwargs
    ) -> List[Article]:

        params = {
            "apiKey": self.api_key,
            "pageSize": page_size
        }

        if source:
            params["sources"] = source
        else:
            params["category"] = category
            params["country"] = country

        try:
            response = requests.get(self.BASE_URL, params=params, timeout=10)
            response.raise_for_status()
            data = response.json()
            if data.get("status") != "ok":
                raise Exception(f"News API error: {data.get('message')}")
            return self._parse_articles(data.get("articles", []), category)
        except requests.RequestException as error:
            print(f"Error fetching articles from News API: {error}")
            return []

    def _parse_articles(self, articles_data, category: str) -> List[Article]:
        articles = []
        for item in articles_data:
            title = item.get("title")
            url = item.get("url")
            if not title or not url:
                continue
            articles.append(Article(
                title=title,
                url=url,
                source=item.get("source", {}).get("name", "Unknown"),
                description=item.get("description"),
                author=item.get("author"),
                published_at=item.get("publishedAt"),
                content=item.get("content"),
                category=category
            ))
        return articles
