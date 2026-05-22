from dotenv import load_dotenv
from components.data_collection.news_api_service import NewsAPIService
from components.data_collection.web_scraper_service import WebScraperService
from components.data_processing.data_processing import DataProcessor
from components.data_processing.visualizer import Visualizer

def main():
    load_dotenv()

    # --- Initialize services ---
    news_service = NewsAPIService()
    scraper_service = WebScraperService()

    # --- User inputs ---
    category = input("Enter news category (e.g., technology, sports, business): ")
    number_of_articles = int(input("Enter number of articles: "))

    # --- Fetch articles from API ---
    articles = news_service.fetch_articles(
        category=category, country="us", page_size=number_of_articles
    )

    # --- Enrich articles via web scraping ---
    enriched_articles = []
    for article in articles:
        enriched_article = scraper_service.scrape_article_details(article)
        enriched_articles.append(enriched_article)

    # --- Display articles ---
    print("\nCollected and Scraped Articles\n")
    for idx, article in enumerate(enriched_articles, start=1):
        print(f"Article {idx}: {article.title} ({article.source})")
        print(f"Author: {article.author or 'Unknown'} | Published: {article.published_at or 'N/A'}")
        print(f"URL: {article.url}")
        print(f"Description: {article.description or 'N/A'}")
        if article.content:
            print(f"Content Preview: {article.content[:300]}...\n")
        else:
            print("Content Preview: Not available\n")
        print("-"*80)

    # --- Data Processing ---
    processor = DataProcessor(enriched_articles)
    df_clean = processor.clean_data()
    summary_table = processor.get_summary()
    print("\nSummary Table (Articles per Category and Source):")
    print(summary_table)

    # --- Combined Visualizations (Static + Interactive) ---
    viz = Visualizer(df_clean)

    # Static Seaborn plots
    viz.plot_articles_by_category()
    viz.plot_articles_by_source()
    viz.plot_category_source_heatmap()

    # Interactive Plotly plots
    viz.plot_interactive_articles_by_category()
    viz.plot_interactive_articles_by_source()
    viz.plot_interactive_category_source_heatmap()


if __name__ == "__main__":
    main()