from sqlalchemy import create_engine

# FORMAT: postgresql://username:password@localhost:5432/database_name
DB_URL = "postgresql://postgres:password@localhost:5432/jobs_db"

def load_to_postgres(df):
    """Securely loads the clean DataFrame into PostgreSQL."""
    if df.empty:
        print("⏭Skipping database load: DataFrame is empty.")
        return

    print("Connecting to PostgreSQL...")
    try:
        engine = create_engine(DB_URL)
        
        # 'replace' drops the table and recreates it. For a real production app, use 'append'
        df.to_sql("market_intelligence", engine, if_exists="replace", index=False)
        print("Data successfully loaded into PostgreSQL Database!")
        
    except Exception as e:
        print(f"Database connection failed. Did you create the database and update the password? Error: {e}")