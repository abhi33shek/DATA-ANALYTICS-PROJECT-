"""
preprocess.py
Cleans raw text before sentiment/emotion analysis:
lowercasing, removing URLs/HTML/punctuation, stripping stopwords, lemmatizing.
"""

import re
import nltk
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer
from nltk.tokenize import word_tokenize

# One-time downloads (safe to call every run — they no-op if already present)
for pkg in ["stopwords", "wordnet", "omw-1.4", "punkt", "punkt_tab"]:
    try:
        nltk.data.find(pkg)
    except LookupError:
        nltk.download(pkg, quiet=True)

STOPWORDS = set(stopwords.words("english"))
LEMMATIZER = WordNetLemmatizer()

URL_RE = re.compile(r"http\S+|www\.\S+")
HTML_RE = re.compile(r"<.*?>")
NON_ALPHA_RE = re.compile(r"[^a-zA-Z\s]")


def clean_text(text: str) -> str:
    """Lowercase, strip URLs/HTML/punctuation, remove stopwords, lemmatize."""
    text = text.lower()
    text = URL_RE.sub("", text)
    text = HTML_RE.sub("", text)
    text = NON_ALPHA_RE.sub(" ", text)

    tokens = word_tokenize(text)
    tokens = [
        LEMMATIZER.lemmatize(tok)
        for tok in tokens
        if tok not in STOPWORDS and len(tok) > 1
    ]
    return " ".join(tokens)


if __name__ == "__main__":
    sample = "I LOVED this product!! Visit http://example.com for more <b>info</b>."
    print("Original:", sample)
    print("Cleaned :", clean_text(sample))
