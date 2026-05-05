# SQL + Python Data Analysis

## Overview

This project demonstrates an end-to-end data analysis workflow using SQL and Python. It involves storing structured data in a database, performing analytical queries, and generating meaningful business insights.

---

## Features

* Load and store data using SQLite
* Perform SQL queries (GROUP BY, ORDER BY, LIMIT)
* Analyze data using Python (pandas)
* Generate business insights from query results
* Combine SQL and Python for end-to-end analysis

---

## Tech Stack

* Python
* SQLite
* Pandas

---

## Dataset

The dataset represents simple sales data with the following fields:

* Customer ID
* Product
* Amount
* Date

---

## Key Analysis Performed

### 1. Total Sales per Customer

Identifies how much each customer has spent.

### 2. Product Sales Ranking

Ranks products based on total revenue.

### 3. Order Count per Customer

Tracks number of purchases made by each customer.

### 4. Top Customers

Finds highest value customers using sorting and limits.

### 5. Monthly Sales Analysis

Aggregates sales data by month to identify trends.

---

## Insights Generated

* Identified top-spending customers
* Determined best-selling products
* Calculated average order value
* Highlighted high-value transactions
* Analyzed sales trends over time

---

## Project Structure

```
sql-python-data-analysis-v2/
│── main.py
│── data.csv
│── database.db
│── README.md
│── requirements.txt
```

---

## How to Run

```bash
pip install pandas
python main.py
```

---

## Future Improvements

* Add data visualization (charts, graphs)
* Use PostgreSQL instead of SQLite
* Build dashboard for interactive analysis

---

## Purpose

This project demonstrates practical skills in SQL, data analysis, and Python integration. It reflects the ability to work with structured data, perform analytical queries, and derive actionable insights.
