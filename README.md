# 🛒 D-Mart Retail Sales Analysis Dashboard

An end-to-end data analysis project on retail sales data — covering data cleaning, EDA using Python/SQL, and an interactive Power BI dashboard.

---

## 📊 Dashboard Preview

### Page 1 — Executive Summary
![Executive Summary](dashboard_page1.png)

### Page 2 — Category & Region Analysis
![Category & Region](dashboard_page2.png)

### Page 3 — Profitability Deep Dive
![Profitability](dashboard_page3.png)

---

## 🔍 Project Overview

| Detail | Info |
|--------|------|
| **Dataset** | D-Mart Superstore Retail Data |
| **Records** | 9,994 transactions |
| **Period** | 2014 – 2017 |
| **Tools** | Python, Pandas, NumPy, SQL, Power BI |

---

## 🛠️ Tools & Technologies

- **Python** — Pandas, NumPy for data cleaning & EDA
- **SQL** — pandasql for data querying and aggregation
- **Power BI** — Interactive dashboard with KPI cards, bar charts, map, scatter plot
- **Excel/CSV** — Data source

---

## 📁 Project Structure

```
D-Mart-Retail-Analysis/
│
├── data_cleaning_eda.py       # Data cleaning + EDA script
├── D_Mart.xlsx                # Original dataset
├── D_Mart_cleaned.csv         # Cleaned dataset (27 columns)
├── dashboard_page1.png        # Executive Summary
├── dashboard_page2.png        # Category & Region Analysis
├── dashboard_page3.png        # Profitability Deep Dive
└── README.md
```

---

## 🧹 Data Cleaning (Python)

- Parsed and extracted **Year, Month, Shipping Days** from date columns
- Created **Profit Margin %** using NumPy
- Added **Loss Flag** to identify unprofitable orders
- Standardized text columns and converted Postal Code to string
- Exported cleaned dataset with **27 columns** (from original 21)

---

## 🔎 SQL Analysis

Performed SQL queries using `pandasql`:
- Sales & Profit by **Category**
- Performance by **Region**
- Top 10 **Sub-Categories** by Profit
- **Year-wise** Sales Trend

---

## 📈 Power BI Dashboard

### Page 1 — Executive Summary
- KPI Cards: Total Sales ($2.3M), Total Profit ($286K), Profit Margin (12.03%), Total Orders (9,994)
- Sales Trend Line Chart (2014–2017)

### Page 2 — Category & Region Analysis
- Sales by Category (Bar Chart)
- Sales by Region (Bar Chart)
- Sales Distribution by State (Map Visual)

### Page 3 — Profitability Deep Dive
- Profit by Sub-Category (Horizontal Bar Chart)
- Discount vs Profit (Scatter Chart)
- Monthly Sales Trend (Area Chart)

---

## 💡 Key Business Insights

1. **Technology** is the highest revenue category ($742K)
2. **West region** leads in sales ($725K), **South** is lowest
3. **Copiers & Phones** are most profitable sub-categories
4. **Tables & Bookcases** are running at a loss
5. **High discounts (>30%)** result in average loss of $107 per order
6. Sales show strong **year-over-year growth** from 2014 to 2017

---

## ▶️ How to Run

1. Clone the repository
```bash
git clone https://github.com/shivajibundela/D-Mart-Retail_Analysis.git
```

2. Install dependencies
```bash
pip install pandas numpy pandasql openpyxl
```

3. Run the cleaning script
```bash
python data_cleaning_eda.py
```

---

## 👤 Author

**Shivaji**
- GitHub: [@shivajibundela](https://github.com/shivajibundela)
- LinkedIn: [shivaji-bundela](https://www.linkedin.com/in/shivaji-bundela-80ab693a7)
