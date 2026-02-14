from pytrends.request import TrendReq
import pandas as pd
import os

def extract_trends():
    os.makedirs('data/raw', exist_ok=True)
    pytrends = TrendReq(hl='en-US', tz=360)
    keywords = [
        "AI Engineer",
        "Data Scientist",
        "Machine Learning",
        "Artificial Intelligence",
        "Deep Learning",
    ]
    
    pytrends.build_payload(kw_list=keywords, timeframe='2019-01-01 2026-02-01')
    trends_df = pytrends.interest_over_time()

    if 'isPartial' in trends_df.columns:
        trends_df = trends_df.drop(columns=['isPartial'])
        
    df_normalized = trends_df.copy()
    for col in df_normalized.columns:
        df_normalized[col] = (df_normalized[col] / df_normalized[col].max()) * 100

    raw_path = 'data/raw/trends_raw.csv'
    df_normalized.to_csv(raw_path, index=True)
    print(f"Google Trends data saved to {raw_path}")

    return df_normalized
if __name__ == "__main__":
    extract_trends()
