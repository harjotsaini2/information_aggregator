import streamlit as st
from dotenv import load_dotenv

from components.data_collection.news_api_service import NewsAPIService
from components.data_collection.web_scraper_service import WebScraperService
from components.data_processing.data_processing import DataProcessor
from components.data_processing.visualizer import Visualizer

load_dotenv()

st.set_page_config(page_title="Information Aggregator", layout="wide")

st.title("📰 Information Aggregator System")
st.write("Fetch news, scrape content, and visualize results in real-time.")

category = st.text_input("Enter news category", "technology")
num_articles = st.number_input("Number of articles", min_value=1, max_value=10, value=3)

if st.button("Fetch News"):

    news_service = NewsAPIService()
    scraper_service = WebScraperService()

    st.info("Fetching articles...")
    articles = news_service.fetch_articles(category, "us", num_articles)

    st.success(f"Fetched {len(articles)} articles")

    enriched_articles = []

    for article in articles:
        try:
            enriched = scraper_service.scrape_article_details(article)
            enriched_articles.append(enriched if enriched else article)
        except:
            enriched_articles.append(article)

    processor = DataProcessor(enriched_articles)
    df = processor.clean_data()

    st.subheader("📊 Summary Table")
    st.dataframe(processor.get_summary())

    st.subheader("📰 Articles")

    for a in enriched_articles:
        st.markdown(f"### {a.title}")
        st.write(f"**Source:** {a.source}")
        st.write(f"**URL:** {a.url}")
        st.write("---")

    st.subheader("📈 Visualizations")

    viz = Visualizer(df)

    viz.plot_articles_by_category()
    viz.plot_articles_by_source()
