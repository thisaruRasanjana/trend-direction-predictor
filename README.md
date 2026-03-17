# Trend Direction Predictor

Predict whether a Google Trends topic will go up or down next week using machine learning.

---

## What This Project Does

This project predicts whether the popularity of a Google Trends topic will increase or decrease in the next week using historical search data. It transforms past trend values into meaningful time-series features and trains machine learning models to learn patterns in the data. The final predictions are explained using an LLM based on recent trend behavior.

---

## How It Works

### 1. Data Collection
- Collected weekly Google Trends data (5 years) using pytrends
- ~20–30 topics across different domains
- Data collected using a Python script (src/collect_trends.py)

### 2. Feature Engineering
- Percentage changes (1w, 2w, 4w)
- Moving averages (4w, 8w)
- Volatility (4w, 8w)
- Seasonality (week of year)

### 3. Baseline
- Naive predictor: next week = same direction as current week

### 4. Modeling
- Logistic Regression
- Random Forest
- XGBoost (best performing)

### 5. Evaluation
- Temporal train/test split (no data leakage)
- Metrics: Accuracy, Precision, Recall, F1 Score

### 6. Error Analysis
- Bias toward predicting upward trends
- Lower recall for upward movements

### 7. LLM Explanation Layer
- Uses Gemini API
- Generates explanations from last 8 weeks of trend data

---

## Results

Model | Accuracy
------|----------
Baseline | 49.55%
Logistic Regression | ~57%
Random Forest | ~58%
XGBoost | ~58.4%

---

## Key Findings

- ML models outperform the baseline
- Tree-based models perform better than linear models
- Model is biased toward predicting upward trends
- Volatility is not the main error factor
- The naive momentum-based baseline achieved ~49.5% accuracy, indicating that trends do not strongly follow momentum and behave in a noisy manner.
- The dataset is imbalanced with ~60% downward trends and ~40% upward trends, which may influence model predictions and contribute to observed biases.

---

## What I Would Improve

- Improve recall for upward trends
- Try advanced time-series models
- Add external data (news/events)
- Improve feature tuning

---

## How To Run

pip install -r requirements.txt

python src/collect_trends.py

Run notebooks in order:
1. notebooks/01_exploration.ipynb
2. notebooks/02_modeling.ipynb
3. notebooks/03_llm_explanations_clean.ipynb

---

## Project Structure

```
data/
  raw/
  processed/
notebooks/
  01_exploration.ipynb
  02_modeling.ipynb
  03_llm_explanations_clean.ipynb
src/
  collect_trends.py
README.md
requirements.txt
```

---

## Tech Stack

- Python
- Pandas, NumPy
- Matplotlib
- Scikit-learn
- XGBoost
- Pytrends
- Google Gemini API

---

## Summary

This project demonstrates a complete ML pipeline: data collection, feature engineering, model training, evaluation, and explanation. It highlights proper time-series validation and understanding model behavior.
