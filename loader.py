import sqlite3
import pandas as pd
from config import DB_PATH

def create_table(conn):
    """Create articles table if it doesn't exist"""
    
    conn.execute("""
        CREATE TABLE IF NOT EXISTS articles (
            id            INTEGER PRIMARY KEY AUTOINCREMENT,
            topic         TEXT,
            title         TEXT,
            description   TEXT,
            source        TEXT,
            author        TEXT,
            url           TEXT UNIQUE,
            published_at  TEXT,
            published_date TEXT,
            published_hour INTEGER,
            title_word_count INTEGER,
            fetched_at    TEXT
        )
    """)
    conn.commit()
    print("Table ready.")

def load(df):
    """Load transformed DataFrame into SQLite, skipping duplicates"""
    
    conn = sqlite3.connect(DB_PATH)
    create_table(conn)
    
    inserted = 0
    skipped  = 0
    
    for _, row in df.iterrows():
        try:
            conn.execute("""
                INSERT INTO articles (
                    topic, title, description, source, author,
                    url, published_at, published_date, published_hour,
                    title_word_count, fetched_at
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """, (
                row["topic"],
                row["title"],
                row["description"],
                row["source"],
                row["author"],
                row["url"],
                str(row["published_at"]),
                str(row["published_date"]),
                row["published_hour"],
                row["title_word_count"],
                row["fetched_at"]
            ))
            inserted += 1
        
        except sqlite3.IntegrityError:
            # URL already exists — skip duplicate
            skipped += 1
    
    conn.commit()
    conn.close()
    
    print(f"Load complete — inserted: {inserted}, skipped: {skipped}")

def fetch_all():
    """Read all articles from SQLite into a DataFrame"""
    
    conn = sqlite3.connect(DB_PATH)
    df = pd.read_sql_query("SELECT * FROM articles", conn)
    conn.close()
    return df

if __name__ == "__main__":
    from extractor import extract_all_topics
    from transformer import transform
    
    df = extract_all_topics()
    df = transform(df)
    load(df)
    
    result = fetch_all()
    print(f"\nTotal records in DB: {len(result)}")
    print(result.head())