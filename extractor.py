import requests
import pandas as pd
from datetime import datetime, timedelta
from config import NEWS_API_KEY, NEWS_API_BASE_URL, TOPICS, DAYS_TO_FETCH, MAX_ARTICLES_PER_TOPIC

def fetch_news(topic):
    """Fetch news articles for a given topic from NewsAPI"""
    
    from_date = (datetime.now() - timedelta(days=DAYS_TO_FETCH)).strftime("%Y-%m-%d")
    to_date = datetime.now().strftime("%Y-%m-%d")
    
    params = {
        "q": topic,
        "from": from_date,
        "to": to_date,
        "language": "en",
        "sortBy": "publishedAt",
        "pageSize": MAX_ARTICLES_PER_TOPIC,
        "apiKey": NEWS_API_KEY
    }
    
    try:
        response = requests.get(NEWS_API_BASE_URL, params=params)
        response.raise_for_status()
        articles = response.json().get("articles", [])
        print(f"Fetched {len(articles)} articles for topic: {topic}")
        return articles
    
    except requests.exceptions.RequestException as e:
        print(f"Error fetching news for topic '{topic}': {e}")
        return []

def extract_all_topics():
    """Fetch news for all topics and combine into a single DataFrame"""
    
    all_articles = []
    
    for topic in TOPICS:
        articles = fetch_news(topic)
        
        for article in articles:
            all_articles.append({
                "topic":        topic,
                "title":        article.get("title", ""),
                "description":  article.get("description", ""),
                "source":       article.get("source", {}).get("name", ""),
                "author":       article.get("author", ""),
                "url":          article.get("url", ""),
                "published_at": article.get("publishedAt", ""),
                "fetched_at":   datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            })
    
    df = pd.DataFrame(all_articles)
    print(f"\nTotal articles fetched across all topics: {len(df)}")
    return df

if __name__ == "__main__":
    df = extract_all_topics()
    print(df.head())