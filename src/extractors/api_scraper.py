import requests
import pandas as pd

def fetch_api_jobs(limit=50):
    """
    Extracts live job data from a public REST API and returns a normalized Pandas DataFrame.
    """
    url = "https://www.arbeitnow.com/api/job-board-api"
    print(f"Fetching live data from {url}...")
    
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status() # Automatically flags HTTP errors (like 404 or 500)
        
        raw_data = response.json().get('data', [])
        
        # Parse the JSON into a structured list of dictionaries
        jobs_list = []
        for job in raw_data[:limit]:
            jobs_list.append({
                "job_title": job.get("title"),
                "company_name": job.get("company_name"),
                "location": job.get("location"),
                "job_type": "API_Lead", # Tagging the source for our database
                "source": "Arbeitnow API"
            })
            
        # Convert to a Pandas DataFrame for easy cleaning later
        df = pd.DataFrame(jobs_list)
        print(f"Successfully extracted {len(df)} jobs from the API.")
        return df

    except requests.exceptions.RequestException as e:
        print(f"API Extraction Failed: {e}")
        # Return an empty DataFrame so the pipeline doesn't break
        return pd.DataFrame()

# Quick test to see if it works locally
if __name__ == "__main__":
    test_df = fetch_api_jobs(5)
    print(test_df.head())