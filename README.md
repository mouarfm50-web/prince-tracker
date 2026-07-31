# E-Commerce Book Price Scraper 📚🕷️

A robust and production-ready Python web scraper built to extract book titles and prices across multiple pages from an online bookstore, clean the data using Regular Expressions, and perform basic data analysis with Pandas.

## 🚀 Features
- **Multi-page Scraping (Pagination):** Automatically scrapes multiple pages to collect data at scale.
- **Anti-Blocking Mechanisms:** Uses custom `User-Agent` headers and random delays (`time.sleep`) to mimic human browsing behavior safely.
- **Data Cleaning:** Uses Regular Expressions (`re`) to parse and clean raw currency strings into clean float values.
- **Data Analysis:** Automatically calculates and displays the average price of all scraped products.
- **CSV Export:** Exports the structured dataset into a clean, well-organized CSV file.

## 🛠️ Built With
- **Python**
- **BeautifulSoup4** (HTML Parsing)
- **Requests** (HTTP Requests)
- **Pandas** (Data manipulation & CSV export)

## ⚙️ How to Run
1. Clone this repository or download the project folder.
2. Install the required dependencies:
   ```bash
   pip install -r requirements.txt