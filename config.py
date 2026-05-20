# News API Configuration using newsapi.com
NEWS_API_KEY = "eb08a2eaab2c40f49a3ed5d8ef40b58c"
NEWS_API_BASE_URL = "https://newsapi.org/v2/everything"

# Topics to track
TOPICS = [
    "technology",
    "artificial intelligence",
    "finance",
    "stocks",
    "world news",
    "science"
]

# Database
DB_PATH = "data/news_pipeline.db"

# Pipeline settings
DAYS_TO_FETCH = 7          # fetch news from last 7 days
MAX_ARTICLES_PER_TOPIC = 100
