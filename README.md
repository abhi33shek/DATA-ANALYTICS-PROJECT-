# 📊 Data Analytics Project Portfolio

Two completed tasks from a data analytics program — data visualization and sentiment analysis — each built as a standalone Python project.

[![Python](https://img.shields.io/badge/Python-3.13-blue?logo=python&logoColor=white)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-Dashboard-FF4B4B?logo=streamlit&logoColor=white)](https://streamlit.io/)
[![NLTK](https://img.shields.io/badge/NLTK-NLP-green)](https://www.nltk.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

🔗 **Connect on LinkedIn:** [linkedin.com/in/abhi33shek](https://www.linkedin.com/in/abhi33shek/)

---

## 🗂️ Repository Structure

```
DATA-ANALYTICS-PROJECT-/
├── sales/                       # ✅ Task 3 — Data Visualization
│   ├── app.py                   # Streamlit dashboard
│   ├── scripts/                 # data generation, cleaning, static charts
│   ├── data/
│   ├── outputs/
│   ├── requirements.txt
│   └── Readme.md
│
└── sentiment_analysis_project/  # ✅ Task 4 — Sentiment Analysis
    ├── main.py                  # end-to-end pipeline runner
    ├── preprocess.py            # text cleaning
    ├── sentiment_classifier.py  # VADER + TextBlob classification
    ├── emotion_detector.py      # NRC lexicon emotion detection
    ├── visualize.py             # charts & word clouds
    ├── data/
    ├── output/
    ├── requirements.txt
    └── README.md
```

---

## ✅ Task 3: Data Visualization — Sales Insights Dashboard

An interactive dashboard that turns raw sales data into charts, KPIs, and filterable views to support business decision-making.

**What it does**
- Cleans and transforms raw sales data with Pandas
- Builds static visualizations with Matplotlib and Seaborn
- Ships an interactive Streamlit dashboard with region/product/date filters
- Surfaces KPIs (total sales, profit, profit margin) and trend charts with Plotly

**Tech stack:** Python · Pandas · NumPy · Matplotlib · Seaborn · Plotly · Streamlit

**Key insights from the dashboard**
- North region drives the most sales
- Laptops contribute the highest profit
- Sales peak in Q4

**Run it**
```bash
cd sales
python -m venv venv
venv\Scripts\activate        # Windows
pip install -r requirements.txt
python scripts/generate_data.py
python scripts/clean_data.py
python scripts/visualizations.py
streamlit run app.py
```

📁 [View project folder](./sales)

---

## ✅ Task 4: Sentiment Analysis — Multi-Source Text Sentiment & Emotion Detection

A Python pipeline that classifies text as positive, negative, or neutral, detects specific emotions, and surfaces sentiment patterns across Amazon reviews, social media, and news — built to inform marketing and product decisions.

**What it does**
- Classifies sentiment (positive/negative/neutral) using VADER and TextBlob
- Detects specific emotions (joy, anger, fear, sadness, trust, and more) via the NRC lexicon
- Runs across multiple text sources (Amazon reviews, social media, news) in one pipeline
- Visualizes sentiment distribution by source, sentiment trends over time, and word clouds
- Prints an auto-generated, plain-language summary of the findings

**Tech stack:** Python · Pandas · NLTK · TextBlob · VADER · NRCLex · Matplotlib · Seaborn · WordCloud

**Run it**
```bash
cd sentiment_analysis_project
python -m venv venv
venv\Scripts\activate        # Windows
pip install -r requirements.txt
python main.py
```
Results land in `output/` as `results.csv` plus PNG charts (sentiment distribution, sentiment trend, word clouds).

📁 [View project folder](./sentiment_analysis_project)

---

## 🚀 Getting Started (whole repo)

```bash
git clone https://github.com/abhi33shek/DATA-ANALYTICS-PROJECT-.git
cd DATA-ANALYTICS-PROJECT-
```

Then follow the "Run it" steps above for whichever project you want to explore — each has its own virtual environment and `requirements.txt`.

---

## 👤 About

Built as part of a data analytics learning track, covering the full path from raw data to visual insight (Task 3) and from raw text to sentiment insight (Task 4).

📫 **LinkedIn:** [linkedin.com/in/abhi33shek](https://www.linkedin.com/in/abhi33shek/)

## 📄 License

The sentiment analysis project is licensed under MIT (see its own [LICENSE](./sentiment_analysis_project/LICENSE)). See each subfolder for its specific license/details.
