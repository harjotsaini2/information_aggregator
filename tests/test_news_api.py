from dotenv import load_dotenv
import os

from components.data_collection.news_api_service import NewsAPIService
from components.data_collection.web_scraper_service import WebScraperService
from components.data_processing.data_processing import DataProcessor
from components.data_processing.visualizer import Visualizer


def main():
    # Load API key from .env
    load_dotenv()

    print("\n=== Information Aggregator Project ===\n")

    # Initialize services
    news_service = NewsAPIService()
    scraper_service = WebScraperService()

    # User input
    category = input("Enter news category (e.g., technology, sports, business): ").strip()
    number_of_articles = int(input("Enter number of articles: "))

    print("\nFetching articles...\n")

    # Fetch articles from News API
    articles = news_service.fetch_articles(
        category=category,
        country="us",
        page_size=number_of_articles
    )

    print(f"Fetched {len(articles)} articles from API\n")

    # Enrich articles safely (IMPORTANT FIX)
    enriched_articles = []

    for article in articles:
        try:
            enriched_article = scraper_service.scrape_article_details(article)

            # Prevent losing articles
            if enriched_article is None:
                enriched_articles.append(article)
            else:
                enriched_articles.append(enriched_article)

        except Exception as e:
            print(f"[Scraping Error] {article.url}")
            print("Reason:", e)

            # fallback to original article
            enriched_articles.append(article)

    print(f"\nSuccessfully processed {len(enriched_articles)} articles\n")

    # -----------------------------
    # Display Articles
    # -----------------------------
    print("\nCollected and Scraped Articles\n")

    for idx, article in enumerate(enriched_articles, start=1):
        print(f"Article {idx}: {article.title} ({article.source})")
        print(f"Author: {article.author or 'Unknown'} | Published: {article.published_at or 'N/A'}")
        print(f"URL: {article.url}")
        print(f"Description: {article.description or 'N/A'}")

        if getattr(article, "content", None):
            print(f"Content Preview: {article.content[:300]}...\n")
        else:
            print("Content Preview: Not available\n")

        print("-" * 80)

    # -----------------------------
    # Data Processing
    # -----------------------------
    processor = DataProcessor(enriched_articles)

    df_clean = processor.clean_data()
    summary_table = processor.get_summary()

    print("\nSummary Table (Articles per Category and Source):")
    print(summary_table)

    # -----------------------------
    # Visualizations
    # -----------------------------
    viz = Visualizer(df_clean)

    print("\nGenerating visualizations...\n")

    # Seaborn (static)
    viz.plot_articles_by_category()
    viz.plot_articles_by_source()
    viz.plot_category_source_heatmap()

    # Plotly (interactive)
    viz.plot_interactive_articles_by_category()
    viz.plot_interactive_articles_by_source()
    viz.plot_interactive_category_source_heatmap()

    print("\nDone!\n")


if __name__ == "__main__":
    main()