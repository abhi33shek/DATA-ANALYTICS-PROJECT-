"""
sentiment_classifier.py
Classifies text as positive / negative / neutral using two lexicon-based
approaches: VADER (tuned for social media) and TextBlob (simpler, general text).
"""

from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer
from textblob import TextBlob

_vader = SentimentIntensityAnalyzer()


def vader_sentiment(text: str) -> dict:
    """Returns compound score (-1 to 1) and a positive/negative/neutral label."""
    scores = _vader.polarity_scores(text)
    compound = scores["compound"]

    if compound >= 0.05:
        label = "positive"
    elif compound <= -0.05:
        label = "negative"
    else:
        label = "neutral"

    return {"compound": compound, "label": label}


def textblob_sentiment(text: str) -> dict:
    """Returns polarity (-1 to 1), subjectivity (0 to 1), and a label."""
    blob = TextBlob(text)
    polarity = blob.sentiment.polarity

    if polarity > 0.1:
        label = "positive"
    elif polarity < -0.1:
        label = "negative"
    else:
        label = "neutral"

    return {"polarity": polarity, "subjectivity": blob.sentiment.subjectivity, "label": label}


if __name__ == "__main__":
    samples = [
        "I absolutely love this, it's amazing!",
        "This is the worst experience I've ever had.",
        "It arrived on Tuesday.",
    ]
    for s in samples:
        print(s)
        print(" VADER   :", vader_sentiment(s))
        print(" TextBlob:", textblob_sentiment(s))
        print()
