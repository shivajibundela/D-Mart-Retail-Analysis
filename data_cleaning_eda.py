import pandas as pd
import numpy as np
import pandasql as ps
import warnings
warnings.filterwarnings('ignore')

print('Libraries loaded successfully!')
df = pd.read_excel('D_Mart.xlsx')
print('Shape:', df.shape)
df.head()
# Check data types
print('Data Types:')
print(df.dtypes)
print('\nShape:', df.shape)
# Check null values
print('Null Values per Column:')
print(df.isnull().sum())
print('\nTotal Nulls:', df.isnull().sum().sum())
# Fix date columns
df['Order Date'] = pd.to_datetime(df['Order Date'])
df['Ship Date'] = pd.to_datetime(df['Ship Date'])

# Extract Year and Month from Order Date
df['Year'] = df['Order Date'].dt.year
df['Month'] = df['Order Date'].dt.month
df['Month_Name'] = df['Order Date'].dt.strftime('%B')

print('Date columns processed!')
df[['Order Date', 'Year', 'Month', 'Month_Name']].head()
# Calculate Shipping Duration (days)
df['Shipping Days'] = (df['Ship Date'] - df['Order Date']).dt.days

print('Shipping Days Stats:')
print(df['Shipping Days'].describe())

# Create Profit Margin column using NumPy
df['Profit Margin %'] = np.where(
    df['Sales'] != 0,
    (df['Profit'] / df['Sales']) * 100,
    0
).round(2)

# Flag negative profit rows
df['Loss Flag'] = np.where(df['Profit'] < 0, 'Loss', 'Profit')

print('New columns added!')
df[['Sales', 'Profit', 'Profit Margin %', 'Loss Flag']].head(10)
# Standardize text columns — strip whitespace
text_cols = ['Ship Mode', 'Segment', 'Region', 'Category', 'Sub-Category']
for col in text_cols:
    df[col] = df[col].str.strip()

# Postal Code — convert to string (not a numeric value)
df['Postal Code'] = df['Postal Code'].astype(str)

print('Text columns cleaned!')
# SQL Query 1: Total Sales and Profit by Category
query1 = """
SELECT 
    Category,
    ROUND(SUM(Sales), 2) AS Total_Sales,
    ROUND(SUM(Profit), 2) AS Total_Profit,
    COUNT(*) AS Total_Orders
FROM df
GROUP BY Category
ORDER BY Total_Sales DESC
"""
result1 = ps.sqldf(query1, locals())
print('Sales & Profit by Category:')
result1
# SQL Query 2: Region-wise Performance
query2 = """
SELECT 
    Region,
    ROUND(SUM(Sales), 2) AS Total_Sales,
    ROUND(SUM(Profit), 2) AS Total_Profit,
    ROUND(AVG(Discount), 3) AS Avg_Discount
FROM df
GROUP BY Region
ORDER BY Total_Sales DESC
"""
result2 = ps.sqldf(query2, locals())
print('Region-wise Performance:')
result2
# SQL Query 3: Top 10 Most Profitable Sub-Categories
query3 = """
SELECT 
    `Sub-Category`,
    ROUND(SUM(Profit), 2) AS Total_Profit,
    ROUND(SUM(Sales), 2) AS Total_Sales
FROM df
GROUP BY `Sub-Category`
ORDER BY Total_Profit DESC
LIMIT 10
"""
result3 = ps.sqldf(query3, locals())
print('Top 10 Sub-Categories by Profit:')
result3
# SQL Query 4: Year-wise Sales Trend
query4 = """
SELECT 
    Year,
    ROUND(SUM(Sales), 2) AS Total_Sales,
    ROUND(SUM(Profit), 2) AS Total_Profit,
    COUNT(DISTINCT `Order ID`) AS Total_Orders
FROM df
GROUP BY Year
ORDER BY Year
"""
result4 = ps.sqldf(query4, locals())
print('Year-wise Sales Trend:')
result4
# Overall KPIs
total_sales = np.sum(df['Sales'])
total_profit = np.sum(df['Profit'])
profit_margin = (total_profit / total_sales) * 100
loss_orders = np.sum(df['Profit'] < 0)

print('===== KEY BUSINESS INSIGHTS =====')
print(f'Total Sales     : ${total_sales:,.2f}')
print(f'Total Profit    : ${total_profit:,.2f}')
print(f'Profit Margin   : {profit_margin:.2f}%')
print(f'Loss Orders     : {loss_orders} ({(loss_orders/len(df)*100):.1f}% of total)')
print(f'Avg Discount    : {np.mean(df["Discount"]):.2%}')
# Discount impact on Profit
high_discount = df[df['Discount'] > 0.3]['Profit'].mean()
low_discount = df[df['Discount'] <= 0.3]['Profit'].mean()

print('Avg Profit — High Discount (>30%):', round(high_discount, 2))
print('Avg Profit — Low Discount  (≤30%):', round(low_discount, 2))
print('\nInsight: High discounts significantly reduce profitability!')
df.to_csv('D_Mart_cleaned.csv', index=False)
print('Cleaned dataset exported as D_Mart_cleaned.csv')
print('Final Shape:', df.shape)
print('New Columns Added:', ['Year', 'Month', 'Month_Name', 'Shipping Days', 'Profit Margin %', 'Loss Flag'])