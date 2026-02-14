from newsapi import NewsApiClient
import json
import os
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv("NEWSAPI_KEY")
newsapi = NewsApiClient(api_key=api_key)

def extract_ai_jobs_news():
    """
    here I will extract AI-related job news articles using NewsAPI
    since with reddit I have some issues with API.
    """
    articles_data = []

    all_articles = newsapi.get_everything(
        q="AI jobs OR machine learning careers OR artificial intelligence employment",
        language="en",
        sort_by="relevancy",
        page_size=100
    )

    for article in all_articles['articles']:
        data = {
            "source": article['source']['name'],
            "author": article['author'],
            "title": article['title'],
            "description": article['description'],
            "content": article['content'],
            "url": article['url'],
            "published_at": article['publishedAt']
        }
        articles_data.append(data)

    os.makedirs('data/raw', exist_ok=True)
    raw_path = os.path.join('data', 'raw', 'newsapi_raw.json')
    with open(raw_path, 'w', encoding='utf-8') as f:
        json.dump(articles_data, f, indent=4)

    print(f"Saved {len(articles_data)} news articles to {raw_path}")

    return articles_data
if __name__ == "__main__":
    extract_ai_jobs_news()
