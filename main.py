import pandas as pd

df = pd.read_csv('data/store_sales_data.csv')

# Step 1: Explore the Data
# The essential first-look checklist:
print(df.shape)          # how many rows/columns?
print(df.columns.to_list())  # what fields do I have?
print(df.head())         # what does the data actually look like?
print(df.dtypes)         # are dates/numbers stored correctly?
print(df.isnull().sum()) # any missing values?
print(df.duplicated().sum())  # any duplicate rows?

## Step 2: Clean & Prepare 

# 1. Fix data types — dates come in as text (str), convert them
df['Order Date'] = pd.to_datetime(df['Order Date'])
df['Ship Date'] = pd.to_datetime(df['Ship Date'])

# 2. Create helper columns you'll reuse constantly
df['Order Year'] = df['Order Date'].dt.year
df['Order Month'] = df['Order Date'].dt.to_period('M')
df['Profit Margin %'] = (df['Profit'] / df['Sales']) * 100

# 3. Sanity checks — catch impossible values
print("Negative sales:", (df['Sales'] < 0).sum())
print("Negative quantity:", (df['Quantity'] < 0).sum())

# 4. Save the cleaned version so you don't repeat this every time
df.to_pickle('data/cleaned_data.pkl')
print("Saved cleaned data.")

## Step 3: Analysis — Answering Business Questions with groupby()
# groupby() is the core tool for this: "group rows by a category, then summarize each group"

# --- Question 1: Which region sells the most? ---
region_summary = df.groupby('Region').agg(
    Total_Sales=('Sales', 'sum'),      # add up all sales per region
    Total_Profit=('Profit', 'sum'),    # add up all profit per region
    Avg_Margin=('Profit Margin %', 'mean'),  # average margin per region
    Orders=('Order ID', 'count')       # how many orders came from each region
).sort_values('Total_Sales', ascending=False)  # biggest region first

print("\n=== Sales by Region ===")
print(region_summary.round(2))  # round(2) = keep only 2 decimal places, easier to read

# --- Question 2: Which product category performs best? ---
category_summary = df.groupby('Category of Goods').agg(
    Total_Sales=('Sales', 'sum'),
    Total_Profit=('Profit', 'sum'),
    Avg_Margin=('Profit Margin %', 'mean')
).sort_values('Total_Sales', ascending=False)

print("\n=== Sales by Category ===")
print(category_summary.round(2))

# --- Question 3: How do Tier 1 / Tier 2 / Village markets compare? ---
city_type_summary = df.groupby('City Type').agg(
    Total_Sales=('Sales', 'sum'),
    Avg_Order_Value=('Sales', 'mean')
).sort_values('Total_Sales', ascending=False)

print("\n=== Sales by City Type ===")
print(city_type_summary.round(2))

# --- Question 4: Sales trend year by year ---
yearly_summary = df.groupby('Order Year').agg(
    Total_Sales=('Sales', 'sum'),
    Total_Profit=('Profit', 'sum')
).sort_index()  # sort_index() here keeps years in order: 2019, 2020, 2021...

print("\n=== Yearly Trend ===")
print(yearly_summary.round(2))

# --- Question 5: Does discount hurt profit margin? ---
# .corr() measures relationship strength between -1 and 1
# Negative number = as discount goes up, margin goes down
correlation = df['Discount'].corr(df['Profit Margin %'])
print(f"\nCorrelation between Discount and Profit Margin: {correlation:.3f}")


## Step 4: Visualize — Turn the Numbers into Charts
import matplotlib.pyplot as plt

# --- Chart 1: Bar chart — Sales by Category ---
cat_data = df.groupby('Category of Goods')['Sales'].sum().sort_values()  # sort so bars go smallest->biggest

fig, ax = plt.subplots(figsize=(9, 5))       # create a figure to draw on, set size
ax.barh(cat_data.index, cat_data.values, color='#2E6F95')  # horizontal bar chart
ax.set_title('Total Sales by Category')
ax.set_xlabel('Total Sales (INR)')
plt.tight_layout()                            # prevents labels from getting cut off
plt.savefig('charts/01_sales_by_category.png', dpi=150)  # save as image file
plt.show()                                     # pop open a window to view it (local only)

# --- Chart 2: Line chart — Yearly Sales Trend ---
yearly_data = df.groupby('Order Year')['Sales'].sum()

fig, ax = plt.subplots(figsize=(9, 5))
ax.plot(yearly_data.index, yearly_data.values, marker='o', color='#2E6F95', linewidth=2.5)
ax.set_title('Sales Trend by Year')
ax.set_xlabel('Year')
ax.set_ylabel('Total Sales (INR)')
plt.tight_layout()
plt.savefig('charts/02_yearly_trend.png', dpi=150)
plt.show()

# --- Chart 3: Scatter plot — Discount vs Profit Margin ---
sample = df.sample(3000, random_state=1)  # take a random sample of 3000 rows so the plot isn't overcrowded

fig, ax = plt.subplots(figsize=(9, 5))
ax.scatter(sample['Discount'], sample['Profit Margin %'], alpha=0.3, color='#2E6F95', s=15)
# alpha=0.3 makes dots semi-transparent so overlapping points are visible
ax.set_title('Discount vs Profit Margin')
ax.set_xlabel('Discount')
ax.set_ylabel('Profit Margin %')
plt.tight_layout()
plt.savefig('charts/03_discount_vs_margin.png', dpi=150)
plt.show()

print("\nAll charts saved in the charts/ folder.")