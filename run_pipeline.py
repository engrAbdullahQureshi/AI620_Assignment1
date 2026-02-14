import os
import pandas as pd
from extract import extract_trends, extract_newsapi,load_kaggle

os.makedirs('data/processed', exist_ok=True)

# storing both in csv and json formats

# 1. Google Trends
trends_df = extract_trends.extract_trends()
trends_csv = 'data/processed/trends_processed.csv'
trends_json = 'data/processed/trends_processed.json'
trends_df.to_csv(trends_csv, index=True)
trends_df.to_json(trends_json, orient='records', lines=True)
print("Trends data processed: CSV + JSON")

# 2. News API 
news_data = extract_newsapi.extract_ai_jobs_news()
news_csv = 'data/processed/newsapi_processed.csv'
news_json = 'data/processed/newsapi_processed.json'

news_df = pd.DataFrame(news_data)
news_df.to_csv(news_csv, index=False)
news_df.to_json(news_json, orient='records', lines=True)
print("NewsAPI data processed: CSV + JSON")

# 3. Kaggle Dataset
jobs_df = load_kaggle.load_kaggle_dataset()
jobs_csv = 'data/processed/jobs_processed.csv'
jobs_json = 'data/processed/jobs_processed.json'
jobs_df.to_csv(jobs_csv, index=False)
jobs_df.to_json(jobs_json, orient='records', lines=True)
print("Kaggle jobs data processed: CSV + JSON")
