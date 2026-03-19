# AI Data Scraping & Trust Scoring Assignment

## 📌 Project Overview
This project implements a multi-source data scraping system and a trust scoring mechanism.  
The system collects structured data from blogs, YouTube videos, and PubMed articles and stores it in JSON format.

---

## 📊 Data Sources
The dataset includes:
- 3 Blog posts
- 2 YouTube videos
- 1 PubMed article

---

## 📁 Project Structure
ai-data-scraping-assignment

scraper.py
trust_score.py
scraped_data.json
README.md

## ⚙️ How It Works
- A structured dataset is created in Python
- Data is stored using JSON format
- Each source includes metadata and content
- Trust score is assigned based on rule-based logic

---

## 🧠 Trust Score Logic
The trust score is calculated using:


Trust Score =
0.25 × Author Credibility

0.20 × Citation Count

0.20 × Domain Authority

0.20 × Recency

0.15 × Medical Disclaimer

Score range: 0 to 1

---

## ⚠️ Edge Cases Handled
- Missing author → lower credibility
- Missing publish date → average recency
- Multiple authors → average score
- Non-English content → language detection
- Long content → chunking

---

## 🛠 Technologies Used
- Python
- JSON

---

## ▶️ How to Run

1. Open terminal
2. Run:


python scraper.py


3. Output file:
- scraped_data.json

---

## 🚀 Conclusion
This project demonstrates structured data handling and trust scoring.  
It can be extended to real-time web scraping and AI-based systems.