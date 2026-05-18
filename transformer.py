import pandas as pd

def transform(df):
    """Clean and transform raw articles DataFrame"""
    
    print("Starting transformation...")
    original_count = len(df)
    
    # 1. Drop rows with missing critical fields
    df = df.dropna(subset=["title", "url"])
    print(f"After dropping nulls: {len(df)} rows remaining")
    
    # 2. Remove duplicates based on URL
    df = df.drop_duplicates(subset=["url"])
    print(f"After removing duplicates: {len(df)} rows remaining")
    
    # 3. Clean text fields
    df["title"]       = df["title"].str.strip()
    df["description"] = df["description"].fillna("No description available").str.strip()
    df["author"]      = df["author"].fillna("Unknown").str.strip()
    df["source"]      = df["source"].str.strip()
    
    # 4. Remove articles with placeholder/removed titles
    df = df[~df["title"].str.contains("\[Removed\]", na=False)]
    
    # 5. Parse and standardise published_at to datetime
    df["published_at"] = pd.to_datetime(df["published_at"], errors="coerce")
    df = df.dropna(subset=["published_at"])
    
    # 6. Extract date and hour columns for analysis
    df["published_date"] = df["published_at"].dt.date
    df["published_hour"] = df["published_at"].dt.hour
    
    # 7. Add article word count from title
    df["title_word_count"] = df["title"].apply(lambda x: len(str(x).split()))
    
    # 8. Normalise topic column
    df["topic"] = df["topic"].str.lower().str.strip()
    
    # 9. Reset index
    df = df.reset_index(drop=True)
    
    print(f"Transformation complete: {original_count} → {len(df)} articles")
    return df

if __name__ == "__main__":
    from extractor import extract_all_topics
    df = extract_all_topics()
    df = transform(df)
    print(df.head())
    print(f"\nColumns: {df.columns.tolist()}")
    print(f"\nData types:\n{df.dtypes}")