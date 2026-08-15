# Sentiment Analysis on Multi-Source Text Data

A Python pipeline that classifies text as positive, negative, or neutral,
detects specific emotions, and surfaces sentiment patterns across Amazon
reviews, social media, and news — built for marketing, product, or social
insight use cases.

## Features

- **Sentiment classification** — positive/negative/neutral via VADER and TextBlob
- **Emotion detection** — joy, anger, fear, sadness, trust, and more via the NRC lexicon
- **Multi-source analysis** — Amazon reviews, social media, and news in one pipeline
- **Trend visualization** — sentiment distribution by source, sentiment over time, word clouds
- **Auto-generated insights** — plain-language summary of what the data shows

## Sample output

Running the pipeline on the included sample dataset produces:

| Sentiment Distribution by Source | Sentiment Trend Over Time |
|---|---|
| ![distribution](output/sentiment_distribution.png) | ![trend](output/sentiment_trend.png) |

## Project structure
```
sentiment_analysis_project/
├── data/
│   └── sample_data.csv      # sample multi-source dataset (swap for your own)
├── output/                  # results.csv + charts get saved here (git-ignored)
├── preprocess.py            # text cleaning (stopwords, lemmatization)
├── sentiment_classifier.py  # VADER + TextBlob positive/negative/neutral
├── emotion_detector.py      # NRC lexicon emotion detection
├── visualize.py             # charts: distribution, trend, word clouds
├── main.py                  # runs the full pipeline end to end
├── requirements.txt
├── .gitignore
└── LICENSE
```

## Setup in VS Code

1. Open this folder in VS Code (`File > Open Folder`).
2. Open a terminal (`` Ctrl+` ``) and create a virtual environment:
   ```
   python -m venv venv
   venv\Scripts\activate        # Windows
   ```
3. Install dependencies:
   ```
   pip install -r requirements.txt
   ```
4. In VS Code, press `Ctrl+Shift+P` → `Python: Select Interpreter` → choose
   the one inside `venv`.
5. Run the pipeline:
   ```
   python main.py
   ```

You'll see a sentiment summary printed in the terminal, and `output/` will
contain `results.csv` plus PNG charts.

## Using your own data

Replace `data/sample_data.csv` with your own file. It just needs three
columns: `text`, `source`, `date` (YYYY-MM-DD). Good real sources:
- **Amazon reviews**: Kaggle has several pre-scraped "Amazon Product Reviews" datasets.
- **Social media**: Kaggle Twitter/X sentiment datasets, or pull live via the Tweepy library if you have API access.
- **News**: NewsAPI.org (free tier) or the `newspaper3k` library to scrape article text.

## Pushing this to GitHub

From inside the project folder:
```
git init
git add .
git commit -m "Initial commit: sentiment analysis pipeline"
git branch -M main
git remote add origin https://github.com/abhi33shek/DATA-ANALYTICS-PROJECT-.git
git push -u origin main
```
The `.gitignore` already excludes your virtual environment and generated
output files, so only the source code and sample data get pushed.

## Extending it (optional, for a stronger project)

- Swap VADER for a trained classifier: use `scikit-learn` (TF-IDF +
  Logistic Regression) on a labeled dataset and compare accuracy against
  the lexicon approach.
- Turn `main.py`'s output into an interactive dashboard with `streamlit`
  (`pip install streamlit`) instead of static PNGs.
- Add topic modeling (e.g. `gensim` LDA) to see *what* people are talking
  about within each sentiment class, not just how they feel about it.

## License

This project is licensed under the MIT License — see [LICENSE](LICENSE) for details.
