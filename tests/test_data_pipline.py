import unittest
from components.data_processing.data_processing import DataProcessor


class TestDataPipeline(unittest.TestCase):

    def setUp(self):

        class Article:
            def __init__(self, title, source, category, url):
                self.title = title
                self.source = source
                self.category = category
                self.url = url  

            def to_dict(self):
                return {
                    "title": self.title,
                    "source": self.source,
                    "category": self.category,
                    "url": self.url   
                }

        self.articles = [
            Article("News 1", "BBC", "sports", "http://a.com"),
            Article("News 2", "CNN", "sports", "http://b.com"),
            Article("News 3", "BBC", "business", "http://c.com"),
        ]

        self.processor = DataProcessor(self.articles)

    def test_clean_data(self):
        df = self.processor.clean_data()

        self.assertFalse(df.empty)
        self.assertIn("category", df.columns)
        self.assertIn("source", df.columns)
        self.assertIn("url", df.columns)   # ✅ important

    def test_summary(self):
        summary = self.processor.get_summary()

        self.assertFalse(summary.empty)
        self.assertIn("count", summary.columns)


if __name__ == "__main__":
    unittest.main()