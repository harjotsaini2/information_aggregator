import requests
from bs4 import BeautifulSoup
from typing import Optional, List
from models.article import Article
from components.part5_oop.base_service import BaseService

class WebScraperService(BaseService):
    def __init__(self):
        super().__init__("Web Scraper Service")
        self.headers = {
            "User-Agent": "Mozilla/5.0 (compatible; StudentInformationAggregator/1.0)"
        }

    def fetch_articles(self, articles: List[Article] = None, **kwargs) -> List[Article]:
        if not articles:
            return []
        return [self.scrape_article_details(a) for a in articles]

    def scrape_article_details(self, article: Article) -> Article:
        try:
            response = requests.get(article.url, headers=self.headers, timeout=10)
            response.raise_for_status()
            soup = BeautifulSoup(response.text, "html.parser")

            content = self._extract_content(soup)
            author = self._extract_author(soup)
            published_at = self._extract_publication_date(soup)

            if content:
                article.content = content
            if author and not article.author:
                article.author = author
            if published_at and not article.published_at:
                article.published_at = published_at

            return article
        except requests.RequestException as error:
            print(f"Could not scrape article: {article.url} ({error})")
            return article

    def _extract_content(self, soup: BeautifulSoup) -> Optional[str]:
        paragraphs = soup.find_all("p")
        content_parts = [p.get_text(strip=True) for p in paragraphs if len(p.get_text(strip=True)) > 40]
        return " ".join(content_parts) if content_parts else None

    def _extract_author(self, soup: BeautifulSoup) -> Optional[str]:
        tags = [{"name": "author"}, {"property": "article:author"}, {"name": "byline"}]
        for tag_attrs in tags:
            tag = soup.find("meta", attrs=tag_attrs)
            if tag and tag.get("content"):
                return tag.get("content")
        return None

    def _extract_publication_date(self, soup: BeautifulSoup) -> Optional[str]:
        tags = [
            {"property": "article:published_time"},
            {"name": "publishdate"}, {"name": "pubdate"},
            {"name": "date"}, {"itemprop": "datePublished"}
        ]
        for tag_attrs in tags:
            tag = soup.find("meta", attrs=tag_attrs)
            if tag and tag.get("content"):
                return tag.get("content")
        time_tag = soup.find("time")
        if time_tag:
            return time_tag.get("datetime") or time_tag.get_text(strip=True)
        return None
