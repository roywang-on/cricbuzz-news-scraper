# 🏏 Cricbuzz News Scraper  
A simple Python web scraper that extracts cricket news from the Cricbuzz homepage.

This project demonstrates:
- Web scraping using `requests`  
- Parsing HTML using `BeautifulSoup`  
- Extracting headlines, article links, and images  
- Saving data into a CSV file  

This is a great beginner-friendly project for learning **Python + Web Scraping + Data Handling**.

---

## 🚀 Features

### ✔ 1. Fetch Cricbuzz homepage  
Uses `requests` to download the homepage HTML.

### ✔ 2. Extract news headlines  
Finds `<a>` tags containing headline text using BeautifulSoup.

### ✔ 3. Scrape article image URLs  
For each news article:
- Visits the article page  
- Extracts the first `<img>` tag’s URL  
- Handles relative and absolute URLs gracefully  

### ✔ 4. Save results to CSV  
Outputs data to: