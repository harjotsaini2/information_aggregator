from abc import ABC, abstractmethod
from typing import List
from models.article import Article


class BaseService(ABC):
    """
    Abstract Base Class for all data collection services.
    """

    def __init__(self, name: str):
        # name tells us which service this is
        # for example "News API Service" or "Web Scraper Service"
        self.name = name

    @abstractmethod
    def fetch_articles(self, **kwargs) -> List[Article]:
        pass

    def __str__(self) -> str:
        # makes it easy to print the service nicely
        return f"[{self.name}]"
