# Data Analytics Journey

This repository is a learning portfolio documenting my progress in data analytics. It brings together practice work, datasets, and project files across Excel, SQL, Python, Power BI, and Tableau. The projects cover the workflow from preparing data and exploring it to creating visualizations and dashboards.

## Project highlights

| Project | Tools | What it covers |
| --- | --- | --- |
| Bike Buyers data cleaning and dashboard | Excel | A bike-buyer workbook with a cleaned working sheet, pivot tables, and dashboard sheets. |
| Layoffs data cleaning | MySQL | Staging the layoffs data, identifying duplicates, standardizing text and dates, handling missing values, and removing unusable records. |
| Layoffs exploratory analysis | MySQL | Summaries by company, year, stage, and month; rolling totals; and yearly company rankings using window functions and CTEs. |
| Cryptocurrency API analysis | Python, pandas | A CoinMarketCap data-extraction and CSV-append workflow, timestamped records, summary analysis, and price-change visualizations. |
| Amazon product price tracker | Python, pandas, Beautiful Soup | Scrapes a product title and price and appends dated observations to a CSV. The script is set up to repeat daily when run. |
| Company revenue web scrape | Python, pandas, Beautiful Soup | Collects a table of large US companies from a web page and saves it to `companies.csv`. |
| Data Professional Survey | Power BI | A final-project Power BI report and its accompanying Excel data workbook. |
| Listings and reviews analysis | Tableau | A Tableau project workbook using listing, review, and calendar data. |

These are portfolio and learning projects; individual files may be tutorials or works in progress rather than polished, independently packaged applications.

## What is in the repository

### Excel

The Excel materials include sales and demographics workbooks, formula practice (including `IF`, text functions, and date/workday functions), `VLOOKUP`/`XLOOKUP`, conditional formatting, charts, and the Bike Buyers cleaning-and-dashboard project.

- Tutorials and practice: `excel/`
- Bike Buyers project workbook and project video: `excel/projects/`
- Sales dataset: `excel/Sales.csv/`

### MySQL

The SQL exercises use the Parks and Recreation sample database and cover `SELECT`, filtering, grouping, joins, set operations, string functions, `CASE`, subqueries, window functions, CTEs, temporary tables, stored procedures, and triggers/events.

- Database setup: `MySQL/Beginner - Parks_and_Rec_Create_db.sql`
- Layoffs data: `MySQL/layoffs.csv`
- Layoffs cleaning and EDA projects: `MySQL/projects/`

### Python

Python practice ranges from fundamentals and problem-solving exercises to pandas and web-scraping work.

- Fundamentals and exercises: `python/`, `python/important_problems.py/`, and `python/oparators and oparands/`
- pandas lessons and sample data: `python/Alex course/pandas/`
- API extraction project: `python/Alex course/pandas/Project/Automate API Extraction + Appending Data + Extra/`
- Amazon price-tracking project: `python/Alex course/pandas/Project/web scraping amazon/`
- Web-scraping lessons and company-table project: `python/Alex course/Webscraping/`

### Power BI

The Power BI practice files cover introductory reports, Power Query, relationships, DAX, drill-down, conditional formatting, bins and lists, and visualizations. The final survey project is in `Power BI/Final Project/`.

### Tableau

Tableau practice includes bins, joins, and video-game-sales analysis. The project workbook and its supporting listing, review, and calendar spreadsheets are in `Tableau/Projects/`.

## Getting started

There is no single application or shared build/test command in this repository. Open each file with its corresponding tool:

- `.xlsx` files with Microsoft Excel or a compatible spreadsheet application.
- `.sql` files with MySQL Workbench or a compatible MySQL client. Load the sample database before running the Parks and Recreation exercises; use the supplied layoffs data for the layoffs projects.
- `.pbix` files with Power BI Desktop.
- `.twb` files with Tableau Desktop or Tableau Public.
- `.py` files with Python and the libraries imported by that particular script.

Some Python scripts contain paths from the original Windows machine. Update those paths to match your local copy before running them. The Amazon scraper repeatedly makes external requests and runs in a daily loop, so run it only when that behavior is intended.

### Cryptocurrency API project

The API project reads and analyzes its saved CSV by default; the API extraction function is present in the script but is not called automatically. To use the function, provide a CoinMarketCap API key through an environment variable rather than placing a key in the source:

```powershell
$env:CMC_PRO_API_KEY = "your_api_key"
```

Then enable or call `api_runner()` in the project script when you intend to fetch new data. Keep API credentials private and rotate any credential that has previously been committed to a repository.

## Repository layout

```text
.
├── excel/       Excel tutorials, datasets, and project workbook
├── MySQL/       SQL lessons, sample data, and cleaning/EDA projects
├── Power BI/    Power BI tutorials and final survey project
├── python/      Python fundamentals, pandas, web scraping, and projects
├── Tableau/     Tableau workbooks, datasets, and project materials
└── student_data.json
```
