import schedule
import time
from main import run_pipeline

def start_scheduler():
    """Schedule pipeline to run daily at 8:00 AM"""
    
    print("Scheduler started — pipeline will run daily at 08:00 AM")
    print("Press Ctrl+C to stop\n")
    
    schedule.every().day.at("08:00").do(run_pipeline)
    
    # Run once immediately on start
    run_pipeline()
    
    while True:
        schedule.run_pending()
        time.sleep(60)

if __name__ == "__main__":
    start_scheduler()