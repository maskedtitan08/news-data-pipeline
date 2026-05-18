from extractor import extract_all_topics
from transformer import transform
from loader import load, fetch_all

def run_pipeline():
    """Run the full ETL pipeline"""
    
    print("=" * 50)
    print("Starting News Pipeline...")
    print("=" * 50)
    
    # Step 1 - Extract
    print("\n[1/3] Extracting articles...")
    df = extract_all_topics()
    
    if df.empty:
        print("No articles fetched. Exiting.")
        return
    
    # Step 2 - Transform
    print("\n[2/3] Transforming articles...")
    df = transform(df)
    
    if df.empty:
        print("No articles remaining after transformation. Exiting.")
        return
    
    # Step 3 - Load
    print("\n[3/3] Loading into database...")
    load(df)
    
    print("\n" + "=" * 50)
    print("Pipeline complete!")
    print("=" * 50)
    
    # Preview
    result = fetch_all()
    print(f"\nTotal records in DB: {len(result)}")
    print(result[["topic", "title", "source", "published_date"]].head(10))

if __name__ == "__main__":
    run_pipeline()