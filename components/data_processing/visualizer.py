import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
import pandas as pd


class Visualizer:
    """
    Combined Visualizer:
    - Seaborn static visualizations
    - Plotly interactive visualizations
    """

    def __init__(self, df: pd.DataFrame):
        self.df = df.copy()

    # ============================
    # SEABORN VISUALIZATIONS
    # ============================

    def plot_articles_by_category(self):
        plt.figure(figsize=(8, 5))

        sns.countplot(
            data=self.df,
            x="category",
            order=self.df["category"].value_counts().index,
            palette="viridis"
        )

        plt.title("Number of Articles by Category")
        plt.xticks(rotation=45)
        plt.tight_layout()
        plt.show()

    def plot_articles_by_source(self, top_n=10):
        top_sources = self.df["source"].value_counts().nlargest(top_n)

        plt.figure(figsize=(8, 5))

        sns.barplot(
            x=top_sources.values,
            y=top_sources.index,
            palette="magma"
        )

        plt.title(f"Top {top_n} News Sources by Number of Articles")
        plt.xlabel("Number of Articles")
        plt.ylabel("Source")
        plt.tight_layout()
        plt.show()

    def plot_category_source_heatmap(self):
        pivot_df = self.df.pivot_table(
            index="category",
            columns="source",
            values="title",
            aggfunc="count",
            fill_value=0
        )

        plt.figure(figsize=(12, 6))
        sns.heatmap(pivot_df, cmap="coolwarm", annot=True, fmt="d")

        plt.title("Heatmap: Articles Count by Category and Source")
        plt.xlabel("Source")
        plt.ylabel("Category")
        plt.tight_layout()
        plt.show()

    # ============================
    # PLOTLY VISUALIZATIONS
    # ============================

    def plot_interactive_articles_by_category(self):
        data = self.df["category"].value_counts().reset_index()
        data.columns = ["category", "count"]

        fig = px.bar(
            data,
            x="category",
            y="count",
            text="count",
            title="Interactive: Articles by Category",
            labels={"category": "Category", "count": "Number of Articles"},
        )

        fig.update_traces(marker_color="rgb(58,200,225)", textposition="auto")
        fig.show()

    def plot_interactive_articles_by_source(self, top_n=10):
        top_sources = (
            self.df["source"]
            .value_counts()
            .nlargest(top_n)
            .reset_index()
        )

        top_sources.columns = ["source", "count"]

        fig = px.bar(
            top_sources,
            x="source",
            y="count",
            text="count",
            title=f"Interactive: Top {top_n} News Sources",
            labels={"source": "Source", "count": "Number of Articles"},
        )

        fig.update_traces(marker_color="rgb(255,127,80)", textposition="auto")
        fig.show()

    def plot_interactive_category_source_heatmap(self):
        pivot_df = self.df.pivot_table(
            index="category",
            columns="source",
            values="title",
            aggfunc="count",
            fill_value=0
        )

        fig = px.imshow(
            pivot_df,
            text_auto=True,
            x=pivot_df.columns,
            y=pivot_df.index,
            color_continuous_scale="Viridis",
            labels=dict(x="Source", y="Category", color="Count")
        )

        fig.update_layout(
            title="Interactive Heatmap: Articles Count by Category and Source"
        )

        fig.show()