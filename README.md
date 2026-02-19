# 🌍 GDP Data Engineering Pipeline

A production-style ETL data pipeline built with Python that extracts GDP data from Wikipedia, transforms it into clean structured data, and exports top economies into a CSV file.

This project demonstrates real-world data engineering workflow including web scraping, data transformation, logging, and error handling.

---

## 🚀 Features

* Automated data extraction from Wikipedia
* Data cleaning and preprocessing
* Convert GDP values to Billion USD
* Structured ETL pipeline (Extract → Transform → Load)
* Logging system for monitoring execution
* Error handling for reliability
* Dynamic user input (choose number of countries)
* CSV output generation
* Production-style Python structure

---

## 🛠 Technologies Used

* Python
* Pandas
* NumPy
* Requests
* Logging
* Web Scraping

---

## 📂 Project Structure

```
gdp-data-pipeline/
│
├── main.py
├── requirements.txt
├── README.md
└── top10_gdp.csv
```

---

## ▶️ How to Run

### 1️⃣ Install dependencies

```
pip install -r requirements.txt
```

### 2️⃣ Run pipeline (default top 10 countries)

```
python main.py
```

### 3️⃣ Run with custom number of countries

Example: Top 5 countries

```
python main.py 5
```

Example: Top 20 countries

```
python main.py 20
```

---

## 📊 Output

Generates a CSV file containing top countries by GDP in Billion USD.

Example output files:

```
top10_gdp.csv
top5_gdp.csv
top20_gdp.csv
```

---

## 🧠 Skills Demonstrated

* ETL Pipeline Design
* Web Scraping from real-world sources
* Data Cleaning & Transformation
* Logging & Error Handling
* Production-style Python coding
* Dynamic pipeline execution

---

## 🎯 Project Purpose

This project was built as part of a data engineering learning journey to demonstrate practical, job-ready skills used by professional data engineers in real-world environments.

---

## 👨‍💻 Author

Aspiring Data Engineer building real-world data engineering projects and pipelines.
