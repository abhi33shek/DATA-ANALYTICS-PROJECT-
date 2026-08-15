"""
main.py
End-to-end pipeline:
  1. Load data (Amazon reviews / social media / news)
  2. Clean text
  3. Classify sentiment (positive/negative/neutral)
  4. Detect specific emotions
  5. Visualize patterns and trends
  6. Print a plain-language summary of findings
"""

import pandas as pd

from preprocess import clean_text
from sentiment_classifier import vader_sentiment
from emotion_detector import detect_emotions
from visualize import generate_all_visuals

DATA_PATH = "data/sample_data.csv"
OUTPUT_CSV = "output/results.csv"


def run_pipeline():
    df = pd.read_csv(DATA_PATH, parse_dates=["date"])
    print(f"Loaded {len(df)} records from {df['source'].nunique()} sources.\n")

    # Step 1: clean text
    df["clean_text"] = df["text"].apply(clean_text)

    # Step 2: sentiment classification
    sentiment_results = df["text"].apply(vader_sentiment)
    df["sentiment_label"] = sentiment_results.apply(lambda r: r["label"])
    df["sentiment_score"] = sentiment_results.apply(lambda r: r["compound"])

    # Step 3: emotion detection
    emotion_results = df["text"].apply(detect_emotions)
    df["top_emotions"] = emotion_results.apply(lambda r: ", ".join(r["top_emotions"]))

    # Step 4: save results
    df.to_csv(OUTPUT_CSV, index=False)
    print(f"Full results saved to {OUTPUT_CSV}\n")

    # Step 5: visualize
    generate_all_visuals(df, output_dir="output")

    # Step 6: plain-language summary
    print_summary(df)


def print_summary(df):
    print("=" * 60)
    print("SENTIMENT SUMMARY")
    print("=" * 60)

    overall = df["sentiment_label"].value_counts(normalize=True) * 100
    print("\nOverall sentiment split:")
    for label, pct in overall.items():
        print(f"  {label:<10}: {pct:.1f}%")

    print("\nSentiment by source:")
    by_source = df.groupby("source")["sentiment_label"].value_counts(normalize=True).unstack(fill_value=0) * 100
    print(by_source.round(1))

    print("\nMost common top emotions:")
    all_emotions = df["top_emotions"].str.split(", ").explode()
    print(all_emotions.value_counts().head(5))

    # Simple auto-generated insight lines — the kind you'd put in a report
    print("\nInsight notes:")
    most_negative_source = by_source["negative"].idxmax() if "negative" in by_source else None
    if most_negative_source:
        print(f"  - '{most_negative_source}' shows the highest share of negative sentiment "
              f"({by_source.loc[most_negative_source, 'negative']:.1f}%) — worth investigating "
              f"for product/service issues or messaging problems.")
    most_positive_source = by_source["positive"].idxmax() if "positive" in by_source else None
    if most_positive_source:
        print(f"  - '{most_positive_source}' skews most positive "
              f"({by_source.loc[most_positive_source, 'positive']:.1f}%) — a good source of "
              f"testimonials or marketing material.")


if __name__ == "__main__":
    run_pipeline()
