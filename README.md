# E-Commerce Sales Analytics

## 📊 Project Overview

This project analyzes an e-commerce sales dataset using Python, Pandas, and Matplotlib.

The goal is to understand sales, profit, product categories, sub-categories, and yearly performance.

## 🛠️ Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Git & GitHub

## 📁 Dataset

The dataset contains 9,994 e-commerce sales records.

It includes information about:

- Orders
- Customers
- Products
- Categories
- Sales
- Quantity
- Discount
- Profit
- Order and shipping dates

## 🔍 Analysis Performed

The project includes:

- Data type checking
- Missing value analysis
- Basic statistical analysis
- Sales and profit by category
- Sales and profit by sub-category
- Sales and profit by year
- Data visualization using Matplotlib

## 📈 Visualizations

The project includes charts for:

1. Sales and Profit by Category
2. Sales by Year
3. Profit by Sub-Category

## 🚀 How to run

### 1. Clone the repository

```bash
git clone https://github.com/praman0024/E-Commerce-Sales-Analytics.git
```

### 2. Go to the project folder

```bash
cd E-Commerce-Sales-Analytics
```

### 3. Install required libraries

```bash
pip install pandas numpy matplotlib
```

### 4. Run the analysis

```bash
python3 python/data_analysis.py
```
# E-Commerce Sales Analytics Dashboard

## Project Overview
An interactive E-Commerce Sales Analytics Dashboard built using Python, Pandas, and Streamlit. It helps analyze sales, profit, orders, and product performance through interactive charts and filters.

## Features
- Total Sales, Total Profit, Total Orders, and Total Quantity KPIs
- Sales analysis by Category and Region
- Monthly Sales Trend
- Top 10 Products by Sales
- Profit analysis by Sub-Category
- Interactive filters for Region, Category, and Year
- Dataset preview

## Technologies Used
- Python
- Pandas
- NumPy
- Matplotlib
- Streamlit

## Project Structure

```text
E-Commerce-Sales-Analytics/
├── data/
│   └── ecommerce_sales.csv
├── dashboard/
│   └── app.py
├── python/
│   └── data_analysis.py
├── sql/
│   └── analysis.sql
├── requirements.txt
└── README.md
```

## Installation and Setup

1. Clone the repository:

```bash
git clone https://github.com/praman0024/E-Commerce-Sales-Analytics.git
cd E-Commerce-Sales-Analytics
```

2. Create and activate a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Run the dashboard:

```bash
python3 -m streamlit run dashboard/app.py
```

## Project Goal
To practice data analysis, data visualization, SQL queries, and interactive dashboard development using an e-commerce sales dataset.

## Author
Praman Patel

GitHub: [praman0024](https://github.com/praman0024)
