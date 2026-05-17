import requests
from bs4 import BeautifulSoup
import pandas as pd

def scrape_web_jobs():
    """Scrapes HTML data using BeautifulSoup and returns a DataFrame."""
    url = "https://realpython.github.io/fake-jobs/"
    print(f"Scraping live web data from {url}...")
    
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        soup = BeautifulSoup(response.content, "html.parser")
        
        jobs_list = []
        job_elements = soup.find_all("div", class_="card-content")
        
        for job in job_elements:
            title = job.find("h2", class_="title").text.strip()
            company = job.find("h3", class_="company").text.strip()
            location = job.find("p", class_="location").text.strip()
            
            jobs_list.append({
                "job_title": title,
                "company_name": company,
                "location": location,
                "job_type": "Scraped_Lead",
                "source": "RealPython Fake Jobs"
            })
            
        df = pd.DataFrame(jobs_list)
        print(f"Successfully scraped {len(df)} jobs from the web.")
        return df

    except Exception as e:
        print(f"Web Scraping Failed: {e}")
        return pd.DataFrame()