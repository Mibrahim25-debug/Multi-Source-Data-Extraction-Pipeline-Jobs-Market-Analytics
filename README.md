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

---

### 📸 System Dashboard
*(Add a screenshot of your beautiful black and chrome HTML dashboard here! Just drag and drop the image into GitHub later).*

---

### 💻 Local Setup & Installation

Want to run this pipeline locally? Follow these simple steps:

**1. Clone the repository**
```bash
git clone [https://github.com/Mibrahim25-debug/MarketSync-ETL-Pipeline.git](https://github.com/Mibrahim25-debug/MarketSync-ETL-Pipeline.git)
cd MarketSync-ETL-Pipeline
