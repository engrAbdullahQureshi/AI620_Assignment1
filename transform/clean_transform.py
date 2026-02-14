import pandas as pd
import os

os.makedirs("data/cleaned", exist_ok=True)

#paths
jobs_csv = os.path.join("data", "processed", "jobs_processed.csv")
trends_csv = os.path.join("data", "processed", "trends_processed.csv")
news_csv = os.path.join("data", "processed", "newsapi_processed.csv")
# Loading datasets
jobs_df = pd.read_csv(jobs_csv)
trends_df = pd.read_csv(trends_csv)
news_df = pd.read_csv(news_csv)

print("Jobs dataset loaded = ", jobs_df.shape)
print("Trends dataset loaded = ", trends_df.shape)
print("News dataset loaded = ", news_df.shape)

# --- Missing Values ---
print("\n Counting Jobs dataset missing values = ")
missing_jobs = jobs_df.isnull().sum()
print(missing_jobs[missing_jobs > 0])

print("\n Counting Trends dataset missing values = ")
missing_trends = trends_df.isnull().sum()
print(missing_trends[missing_trends > 0])

print("\n Counting News dataset missing values = ")
missing_news = news_df.isnull().sum()   
print(missing_news[missing_news > 0])

# --- Duplicates ---
print("\n--- Jobs Dataset Duplicate values =")
print(f"Duplicate rows: {jobs_df.duplicated().sum()}")

print("\n  Trends Dataset Duplicate values = ")
print(f"Duplicate rows: {trends_df.duplicated().sum()}")

print("\n  News Dataset Duplicate values = ")
print(f"Duplicate rows: {news_df.duplicated().sum()}")


# "Handling missing values and duplicates values"
#FOR JOBS DATASET
jobs_df["ai_keywords"] = jobs_df["ai_keywords"].fillna("Not Specified")
jobs_df["ai_skills"] = jobs_df["ai_skills"].fillna("Not Specified")
jobs_df = jobs_df.drop_duplicates()
text_columns = ["country", "region", "city", "industry", 
                "job_title", "seniority_level", "company_size"]

for col in text_columns:
    jobs_df[col] = jobs_df[col].str.strip().str.title()

print("\nJobs Dataset Summary Statistics =")
print(jobs_df.describe())
jobs_df.to_csv("data/cleaned/jobs_cleaned.csv", index=False)

#FOR TRENDS DATASET
trends_df = trends_df.drop_duplicates()
trends_df["date"] = pd.to_datetime(trends_df["date"])
print("\nTrends Dataset Summary = ")
print(trends_df.describe())
trends_df.to_csv("data/cleaned/trends_cleaned.csv", index=False)

#FOR NEWS DATASET
news_df["author"] = news_df["author"].fillna("Unknown")
news_df["description"] = news_df["description"].fillna("No Description")
news_df = news_df.drop_duplicates()
news_df["published_at"] = pd.to_datetime(news_df["published_at"])
news_df["title"] = news_df["title"].str.strip()
news_df["source"] = news_df["source"].str.strip().str.title()
print("\nNews Dataset Summary:")
print(news_df.describe())
news_df.to_csv("data/cleaned/news_cleaned.csv", index=False)



