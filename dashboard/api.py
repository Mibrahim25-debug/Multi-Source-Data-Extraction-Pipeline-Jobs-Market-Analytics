from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import create_engine
import pandas as pd

app = FastAPI()

# Allow the HTML file to talk to this API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Your database connection
DB_URL = "postgresql://postgres:password@localhost:5432/jobs_db"

@app.get("/api/market-data")
def get_market_data():
    """Fetches clean data from PostgreSQL and sends it to the frontend."""
    try:
        engine = create_engine(DB_URL)
        # Fetch the latest 50 records for the table
        df = pd.read_sql("SELECT * FROM market_intelligence ORDER BY ingested_at DESC LIMIT 50", engine)
        
        # Calculate stats for the dashboard
        total_jobs = len(df)
        sources = df['source'].value_counts().to_dict()
        
        return {
            "status": "success",
            "metrics": {
                "total_extracted": total_jobs,
                "sources_breakdown": sources
            },
            "table_data": df.to_dict(orient="records")
        }
    except Exception as e:
        return {"status": "error", "message": str(e)}

# To run: uvicorn dashboard.api:app --reload