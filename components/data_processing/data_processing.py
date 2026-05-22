import pandas as pd
from typing import List
from models.article import Article

class DataProcessor:
    def __init__(self, articles: List[Article]):
        self.articles = articles
        self.df = self._articles_to_dataframe()

    def _articles_to_dataframe(self) -> pd.DataFrame:
        return pd.DataFrame([a.to_dict() for a in self.articles])

    def clean_data(self) -> pd.DataFrame:
        df = self.df.copy()
        df.drop_duplicates(subset="url", inplace=True)
        df.fillna({"author": "Unknown", "category": "Uncategorized"}, inplace=True)
        self.df = df
        return df

    def get_summary(self) -> pd.DataFrame:
        return self.df.groupby(["category", "source"]).size().reset_index(name="count")
