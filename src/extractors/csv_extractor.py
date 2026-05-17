import pandas as pd
import os

def load_csv_data():
    """Extracts historical data from a local CSV."""
    # Go up two folders from this script, then into 'data'
    file_path = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(__file__))), "data", "skills_demand.csv")
    print(f"Loading static CSV data from {file_path}...")
    
    try:
        df = pd.read_csv(file_path)
        print(f"Successfully loaded {len(df)} records from CSV.")
        return df
    except Exception as e:
        print(f"CSV Loading Failed: {e}")
        return pd.DataFrame()