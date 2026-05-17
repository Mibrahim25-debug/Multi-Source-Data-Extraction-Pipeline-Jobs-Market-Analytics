from apscheduler.schedulers.blocking import BlockingScheduler
from src.extractors.api_scraper import fetch_api_jobs
from src.extractors.web_scraper import scrape_web_jobs
from src.extractors.csv_extractor import load_csv_data
from src.transformers.cleaner import clean_and_merge
from src.loaders.db_loader import load_to_postgres

def run_pipeline():
    """The main ETL orchestration function."""
    print("\n" + "="*50)
    print("STARTING AUTOMATED ETL PIPELINE...")
    print("="*50)
    
    # 1. EXTRACT
    api_data = fetch_api_jobs(limit=100)
    web_data = scrape_web_jobs()
    csv_data = load_csv_data()
    
    # 2. TRANSFORM
    clean_data = clean_and_merge(api_data, web_data, csv_data)
    
    # 3. LOAD
    load_to_postgres(clean_data)
    
    print("="*50)
    print("🏆 PIPELINE RUN COMPLETE. Sleeping until next schedule.")
    print("="*50 + "\n")

if __name__ == "__main__":
    # Run it once immediately so you can see it work
    run_pipeline()
    
    # Setup the automated schedule
    print("⏱Initializing 24-hour scheduler...")
    scheduler = BlockingScheduler()
    scheduler.add_job(run_pipeline, 'interval', hours=24)
    
    try:
        scheduler.start()
    except KeyboardInterrupt:
        print("\nScheduler stopped manually.")