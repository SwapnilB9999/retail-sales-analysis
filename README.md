# Indian Retail Sales Analysis

A data analysis project exploring 100,000 retail transactions from an Indian retail chain (2019-2023), covering regional performance, category trends, and profitability drivers.

## 📊 Project Overview

This project analyzes sales data across 10 Indian states and 4 regions to uncover business insights around discounting strategy, regional performance, and profitability.

**Tech stack:** Python, Pandas, Matplotlib

## 🔍 Key Insights

- **Discounting hurts margin:** Discount level and profit margin show a moderate negative correlation (-0.55) — higher discounts consistently reduce profitability.
- **Balanced regional performance:** All four regions (East, South, North, West) perform within ~2% of each other, indicating a stable, well-distributed business.
- **Category performance is even:** All 6 product categories contribute similarly to total sales, with no single dominant category.
- **Village/Tier 2 markets perform close to Tier 1 cities**, suggesting low-risk expansion opportunity into smaller markets.
- **Flat year-over-year sales (2019-2023)** — a signal worth investigating for growth strategy.

## 📁 Project Structure
retail-sales-analysis/
├── data/
│   └── store_sales_data.csv       # raw dataset
├── charts/                         # generated chart images
├── main.py                         # full pipeline: explore, clean, analyze, visualize
├── requirements.txt
└── README.md

## 🚀 How to Run

```bash
# clone the repo
git clone https://github.com/SwapnilB9999/retail-sales-analysis.git
cd retail-sales-analysis

# set up virtual environment
python -m venv venv
venv\Scripts\activate      # Windows
source venv/bin/activate   # Mac/Linux

# install dependencies
pip install -r requirements.txt

# run the analysis
python main.py
```
