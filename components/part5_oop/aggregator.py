from typing import List
from models.article import Article
from components.part5_oop.base_service import BaseService
from components.part1_2_data_collection.news_api_service import NewsAPIService
from components.part1_2_data_collection.web_scraper_service import WebScraperService
from components.part3_4_processing_visualisation.data_processing import DataProcessor
from components.part3_4_processing_visualisation.visualizer import Visualizer
from components.part5_oop.article_filter import ArticleFilter


class Aggregator:

    def __init__(self, services: List[BaseService]):
        # accepts any list of services that inherit BaseService
        self.services = services
        self.articles: List[Article] = []

    def run(self, category: str = "technology", page_size: int = 10):
        print(f"\nStarting Information Aggregator")
        print(f"Category: {category} | Articles: {page_size}\n")

        # Step 1: Fetch articles from News API
        raw_articles = []
        news_service = self._get_service(NewsAPIService)
        if news_service:
            print(f"Fetching from {news_service}...")
            raw_articles = news_service.fetch_articles(
                category=category,
                page_size=page_size
            )
            print(f"Fetched {len(raw_articles)} articles\n")

        # Step 2: Enrich articles using the scraper
        scraper_service = self._get_service(WebScraperService)
        if scraper_service and raw_articles:
            print(f"Enriching with {scraper_service}...")
            self.articles = scraper_service.fetch_articles(articles=raw_articles)
            print(f"Enriched {len(self.articles)} articles\n")
        else:
            self.articles = raw_articles

        # Step 3: Process the data
        print("Processing and cleaning data...")
        processor = DataProcessor(self.articles)
        df_clean = processor.clean_data()
        summary = processor.get_summary()
        print("\nSummary Table (Articles per Category and Source):")
        print(summary)

        # Step 4: Visualise the data
        print("\nGenerating visualisations...")
        viz = Visualizer(df_clean)
        viz.plot_articles_by_category()
        viz.plot_articles_by_source()
        viz.plot_category_source_heatmap()
        viz.plot_interactive_articles_by_category()
        viz.plot_interactive_articles_by_source()
        viz.plot_interactive_category_source_heatmap()

        # Step 5: Optional filtering
        self._offer_filter()

        print("\nDone\n")
        return self.articles

    def get_articles(self) -> List[Article]:
        # controlled access to articles from outside the class
        return self.articles

    def _get_service(self, service_type):
        for service in self.services:
            if isinstance(service, service_type):
                return service
        print(f"Warning: No {service_type.__name__} found.")
        return None

    def _offer_filter(self):
        print("\nWould you like to filter articles?")
        choice = input("Enter y for yes or n for no: ").lower()

        if choice != "y":
            return

        article_filter = ArticleFilter(self.articles)

        print("\nFilter options:")
        print("1 - By keyword")
        print("2 - By source")
        print("3 - By keyword and source")
        option = input("Choose 1, 2 or 3: ")

        print(f"\nAvailable sources: {article_filter.get_unique_sources()}")

        if option == "1":
            keyword = input("Enter keyword: ")
            filtered = article_filter.by_keyword(keyword)
        elif option == "2":
            source = input("Enter source name: ")
            filtered = article_filter.by_source(source)
        elif option == "3":
            keyword = input("Enter keyword: ")
            source = input("Enter source name: ")
            filtered = article_filter.by_keyword_and_source(keyword, source)
        else:
            filtered = article_filter.get_all()

        print(f"\nFound {len(filtered)} articles:\n")
        for idx, article in enumerate(filtered, start=1):
            print(f"{idx}. {article.title}")
            print(f"   Source: {article.source}")
            print(f"   URL: {article.url}")
            print("-" * 60)
