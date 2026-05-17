# ⚡ MarketSync: Multi-Source ETL Pipeline

![PostgreSQL](https://img.shields.io/badge/PostgreSQL-316192?style=for-the-badge&logo=postgresql&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-005571?style=for-the-badge&logo=fastapi)
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white)

**MarketSync** is an automated Data Engineering architecture that extracts live job market data from isolated sources (REST APIs, Web Scrapers, and static CSV files), cleans it, and unifies it into a single PostgreSQL Data Warehouse. 

The data is then served via a high-performance FastAPI backend to a modern, dark-mode executive dashboard, providing real-time market intelligence without manual data entry.

---

### 🚀 Architecture Overview

This project demonstrates a complete end-to-end data lifecycle:

1. **Extract:** Orchestrates multiple ingestion methods simultaneously.
   * Pulls live JSON data from public REST APIs.
   * Scrapes live HTML job boards using BeautifulSoup.
   * Ingests historical data from local CSV archives.
2. **Transform:** Normalizes messy data using strict `Pandas` logic (standardizing text, handling missing values, assigning origin tags).
3. **Load:** Securely upserts the clean data into a relational `PostgreSQL` database using `SQLAlchemy`.
4. **Serve:** A `FastAPI` REST server acts as a bridge, securely delivering the database records to the frontend.
5. **Visualize:** A custom, responsive UI built with Tailwind CSS and Chart.js displays the unified data feed in a sleek executive dashboard.

### 💻 Local Setup & Installation

2. Install dependencies

Bash
pip install requests beautifulsoup4 pandas sqlalchemy psycopg2-binary fastapi uvicorn
3. Database Configuration

Ensure you have PostgreSQL installed.

Create a database named jobs_db.

Update the DB_URL string in both src/loaders/db_loader.py and dashboard/api.py with your local Postgres credentials.

4. Run the Architecture

To run the ETL Pipeline: python main.py

To launch the API Server: python -m uvicorn dashboard.api:app --reload

To view the Dashboard: Open dashboard/index.html in your web browser.

🤝 Connect & Hire
Built by Ibrahim Awan
Data Automation Engineer | ETL Pipelines & API Integration

I engineer robust data pipelines, build custom APIs, and automate complex workflows for enterprise clients. If your business needs to stop relying on manual data entry and start relying on automated architecture, let's talk.

💼 Hire me directly on Upwork: View My Profile


---

### Part 2: The GitHub Upload Commands

Now that your project is clean and your `README.md` is saved, let's push this masterpiece to the internet. 

1. Go to your [GitHub profile](https://github.com/Mibrahim25-debug) and click the **New** repository button.
2. Name the repository exactly this: `MarketSync-ETL-Pipeline`
3. Make it **Public**, leave everything else blank, and click **Create repository**.
4. GitHub will give you a link that looks like `https://github.com/Mibrahim25-debug/MarketSync-ETL-Pipeline.git`. Copy it.

Now, open your VS Code terminal and run these exact commands one by one to send your code to GitHub:

