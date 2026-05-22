from dataclasses import dataclass
from typing import Optional

@dataclass
class Article:
    title: str
    url: str
    source: str
    description: Optional[str] = None
    author: Optional[str] = None
    published_at: Optional[str] = None
    content: Optional[str] = None
    category: Optional[str] = None

    def to_dict(self):
        return {
            "title": self.title,
            "url": self.url,
            "source": self.source,
            "description": self.description,
            "author": self.author,
            "published_at": self.published_at,
            "content": self.content,
            "category": self.category
        }
