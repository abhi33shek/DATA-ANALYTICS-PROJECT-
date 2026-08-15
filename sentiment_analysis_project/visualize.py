"""
visualize.py
Builds charts to understand public opinion and sentiment trends:
- sentiment distribution per source
- sentiment trend over time
- word cloud of frequent terms per sentiment class
"""

import os
import matplotlib
matplotlib.use("Agg")  # safe for headless/script runs; VS Code will still open the saved PNGs
import matplotlib.pyplot as plt
import seaborn as sns
from wordcloud import WordCloud

sns.set_theme(style="whitegrid")


def plot_sentiment_distribution(df, output_path):
    plt.figure(figsize=(8, 5))
    order = ["positive", "neutral", "negative"]
    sns.countplot(data=df, x="source", hue="sentiment_label", hue_order=order)
    plt.title("Sentiment Distribution by Source")
    plt.xlabel("Source")
    plt.ylabel("Count")
    plt.legend(title="Sentiment")
    plt.tight_layout()
    plt.savefig(output_path, dpi=150)
    plt.close()


def plot_sentiment_trend(df, output_path):
    plt.figure(figsize=(9, 5))
    trend = (
        df.groupby([df["date"].dt.to_period("M"), "sentiment_label"])
        .size()
        .unstack(fill_value=0)
    )
    trend.index = trend.index.astype(str)
    trend.plot(kind="line", marker="o", ax=plt.gca())
    plt.title("Sentiment Trend Over Time")
    plt.xlabel("Month")
    plt.ylabel("Number of Mentions")
    plt.legend(title="Sentiment")
    plt.tight_layout()
    plt.savefig(output_path, dpi=150)
    plt.close()


def plot_wordcloud(df, sentiment_label, output_path):
    text = " ".join(df[df["sentiment_label"] == sentiment_label]["clean_text"])
    if not text.strip():
        return
    wc = WordCloud(width=800, height=400, background_color="white").generate(text)
    plt.figure(figsize=(10, 5))
    plt.imshow(wc, interpolation="bilinear")
    plt.axis("off")
    plt.title(f"Frequent Terms — {sentiment_label.capitalize()} Sentiment")
    plt.tight_layout()
    plt.savefig(output_path, dpi=150)
    plt.close()


def generate_all_visuals(df, output_dir="output"):
    os.makedirs(output_dir, exist_ok=True)
    plot_sentiment_distribution(df, os.path.join(output_dir, "sentiment_distribution.png"))
    plot_sentiment_trend(df, os.path.join(output_dir, "sentiment_trend.png"))
    for label in ["positive", "negative", "neutral"]:
        plot_wordcloud(df, label, os.path.join(output_dir, f"wordcloud_{label}.png"))
    print(f"Charts saved to {output_dir}/")
