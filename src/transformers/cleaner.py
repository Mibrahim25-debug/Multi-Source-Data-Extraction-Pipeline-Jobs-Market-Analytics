import pandas as pd
from datetime import datetime

def clean_and_merge(api_df, web_df, csv_df):
    """Merges multiple sources and cleans the data for the database."""
    print("Starting data transformation and merging...")
    
    # Combine all dataframes into one
    master_df = pd.concat([api_df, web_df, csv_df], ignore_index=True)
    
    if master_df.empty:
        print("Warning: No data to process.")
        return master_df
        
    # Clean string data: remove extra whitespace and make titles title-case
    master_df['job_title'] = master_df['job_title'].astype(str).str.strip().str.title()
    master_df['location'] = master_df['location'].astype(str).str.strip()
    
    # Drop rows where the job title is missing
    master_df = master_df.dropna(subset=['job_title'])
    
    # Add a timestamp so the database knows when this run happened
    master_df['ingested_at'] = datetime.now()
    
    print(f"Transformation complete. Final dataset contains {len(master_df)} clean records.")
    return master_df