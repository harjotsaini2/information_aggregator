import unittest
from components.data_collection.web_scraper_service import WebScraperService


class TestScraper(unittest.TestCase):

    def setUp(self):
        self.scraper = WebScraperService()

        # Dummy article object (safe test)
        class Article:
            def __init__(self):
                self.url = "https://example.com"
                self.title = "Test"
                self.source = "TestSource"
                self.author = None
                self.published_at = None
                self.description = None
                self.content = None

        self.article = Article()

    def test_scrape_article(self):
        result = self.scraper.scrape_article_details(self.article)

        # Should return article (or fallback safely)
        self.assertIsNotNone(result)
        self.assertTrue(hasattr(result, "url"))


if __name__ == "__main__":
    unittest.main()