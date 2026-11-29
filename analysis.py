import pandas as pd
import matplotlib.pyplot as plt

# Load the retail sales dataset
df = pd.read_csv("data/Sample - Superstore.csv", encoding="cp1252")

# Display first five rows
print("FIRST FIVE ROWS")
print(df.head())

# Display dataset information
print("\nDATASET INFORMATION")
df.info()

# Display number of rows and columns
print("\nDATASET SHAPE")
print(df.shape)
# BASIC SALES ANALYSIS

print("\n========== SALES ANALYSIS ==========")

# Calculate total sales
total_sales = df["Sales"].sum()
print("Total Sales:", round(total_sales, 2))

# Calculate total profit
total_profit = df["Profit"].sum()
print("Total Profit:", round(total_profit, 2))

# Calculate total orders
total_orders = df["Order ID"].nunique()
print("Total Orders:", total_orders)

# Calculate average sales
average_sales = df["Sales"].mean()
print("Average Sales:", round(average_sales, 2))
# PRODUCT CATEGORY ANALYSIS

print("\n========== CATEGORY ANALYSIS ==========")

# Calculate sales for each category
category_sales = df.groupby("Category")["Sales"].sum()

print("\nSales by Category:")
print(category_sales)

# Calculate profit for each category
category_profit = df.groupby("Category")["Profit"].sum()

print("\nProfit by Category:")
print(category_profit)

# Find the category with highest sales
best_category = category_sales.idxmax()

print("\nBest Selling Category:", best_category)
# REGION ANALYSIS

print("\n========== REGION ANALYSIS ==========")

# Calculate sales by region
region_sales = df.groupby("Region")["Sales"].sum()

print("\nSales by Region:")
print(region_sales)

# Find the highest sales region
best_region = region_sales.idxmax()

print("\nHighest Sales Region:", best_region)
# CATEGORY SALES GRAPH

plt.figure(figsize=(8, 5))

category_sales.plot(kind="bar")

plt.title("Sales by Product Category")
plt.xlabel("Category")
plt.ylabel("Total Sales")

plt.tight_layout()
plt.savefig("reports/category_sales.png")
plt.show()
# REGION SALES GRAPH

plt.figure(figsize=(8, 5))

region_sales.plot(kind="bar")

plt.title("Sales by Region")
plt.xlabel("Region")
plt.ylabel("Total Sales")

plt.tight_layout()
plt.savefig("reports/region_sales.png")
plt.show()
# MONTHLY SALES ANALYSIS

print("\n========== MONTHLY SALES ANALYSIS ==========")

# Convert Order Date into date format
df["Order Date"] = pd.to_datetime(
    df["Order Date"], errors="coerce"
)

# Group sales by month
monthly_sales = df.groupby(
    df["Order Date"].dt.to_period("M")
)["Sales"].sum()

print("\nMonthly Sales:")
print(monthly_sales)

# Find the month with highest sales
best_month = monthly_sales.idxmax()

print("\nHighest Sales Month:", best_month)
print("Highest Monthly Sales:", round(monthly_sales.max(), 2))
# MONTHLY SALES TREND GRAPH

plt.figure(figsize=(12, 5))

monthly_sales.plot(kind="line", marker="o")

plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Total Sales")
plt.xticks(rotation=45)

plt.tight_layout()
plt.savefig("reports/monthly_sales.png")
plt.show()
# =====================================
# RETAIL SALES DASHBOARD
# =====================================

print("\nCreating Retail Sales Dashboard...")

# Calculate profit by category
category_profit = df.groupby("Category")["Profit"].sum()

# Create dashboard layout
fig, axes = plt.subplots(2, 2, figsize=(14, 9))

# 1. Category Sales
category_sales.plot(
    kind="bar",
    ax=axes[0, 0],
    title="Sales by Category"
)
axes[0, 0].set_ylabel("Sales")
axes[0, 0].tick_params(axis="x", rotation=0)

# 2. Region Sales
region_sales.plot(
    kind="bar",
    ax=axes[0, 1],
    title="Sales by Region"
)
axes[0, 1].set_ylabel("Sales")
axes[0, 1].tick_params(axis="x", rotation=0)

# 3. Monthly Sales Trend
axes[1, 0].plot(
    monthly_sales.index.astype(str),
    monthly_sales.values,
    marker="o"
)
axes[1, 0].set_title("Monthly Sales Trend")
axes[1, 0].set_ylabel("Sales")
axes[1, 0].tick_params(axis="x", rotation=45)

# 4. Profit by Category
category_profit.plot(
    kind="bar",
    ax=axes[1, 1],
    title="Profit by Category"
)
axes[1, 1].set_ylabel("Profit")
axes[1, 1].tick_params(axis="x", rotation=0)

# Add dashboard title and business metrics
fig.suptitle(
    "RETAIL SALES ANALYSIS DASHBOARD",
    fontsize=18,
    fontweight="bold"
)

fig.text(
    0.5, 0.92,
    f"Total Sales: {total_sales:,.2f} | "
    f"Total Profit: {total_profit:,.2f} | "
    f"Total Orders: {total_orders:,} | "
    f"Average Sales: {average_sales:,.2f}",
    ha="center",
    fontsize=10
)

plt.tight_layout(rect=[0, 0, 1, 0.89])

# Save dashboard
plt.savefig("reports/retail_sales_dashboard.png")

plt.show()

print("\nDashboard created successfully!")
# DATA CLEANING ANALYSIS

print("\n========== DATA CLEANING ==========")

# Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Check duplicate records
duplicate_count = df.duplicated().sum()

print("\nDuplicate Records:", duplicate_count)

# Check total rows before cleaning
print("\nRows Before Cleaning:", len(df))

# Remove duplicate records
df = df.drop_duplicates()

# Check rows after cleaning
print("Rows After Cleaning:", len(df))

# Check dataset information
print("\nFinal Dataset Information:")
print(df.info())
# CUSTOMER ANALYSIS

print("\n========== CUSTOMER ANALYSIS ==========")

# Calculate sales by customer
customer_sales = df.groupby("Customer Name")["Sales"].sum()

# Find top 10 customers
top_customers = customer_sales.sort_values(
    ascending=False
).head(10)

print("\nTOP 10 CUSTOMERS BY SALES:")
print(top_customers)

# Calculate sales by customer segment
segment_sales = df.groupby("Segment")["Sales"].sum()

print("\nSALES BY CUSTOMER SEGMENT:")
print(segment_sales)

# Find the highest sales segment
best_segment = segment_sales.idxmax()

print("\nBEST CUSTOMER SEGMENT:", best_segment)
# TOP 10 CUSTOMERS GRAPH

plt.figure(figsize=(10, 6))

top_customers.sort_values().plot(kind="barh")

plt.title("Top 10 Customers by Sales")
plt.xlabel("Total Sales")
plt.ylabel("Customer Name")

plt.tight_layout()

plt.savefig("reports/top_customers.png")

plt.show()
# PRODUCT PERFORMANCE ANALYSIS

print("\n========== PRODUCT ANALYSIS ==========")

# Calculate sales by product
product_sales = df.groupby("Product Name")["Sales"].sum()

# Find top 10 products by sales
top_products = product_sales.sort_values(
    ascending=False
).head(10)

print("\nTOP 10 PRODUCTS BY SALES:")
print(top_products)

# Calculate profit by product
product_profit = df.groupby("Product Name")["Profit"].sum()

# Find top 10 products by profit
top_profit_products = product_profit.sort_values(
    ascending=False
).head(10)

print("\nTOP 10 PRODUCTS BY PROFIT:")
print(top_profit_products)

# Find product with highest sales
print("\nHIGHEST SALES PRODUCT:")
print(product_sales.idxmax())

# Find product with lowest profit
print("\nLOWEST PROFIT PRODUCT:")
print(product_profit.idxmin())
# TOP 10 PRODUCTS GRAPH

plt.figure(figsize=(12, 7))

top_products.sort_values().plot(kind="barh")

plt.title("Top 10 Products by Sales")
plt.xlabel("Total Sales")
plt.ylabel("Product Name")

plt.tight_layout()

plt.savefig("reports/top_products.png")

plt.show()
# BUSINESS INSIGHTS AND FINDINGS

print("\n========== BUSINESS INSIGHTS ==========")

# 1. Highest sales category
print("\n1. Highest Sales Category:")
print(category_sales.idxmax())

# 2. Highest profit category
print("\n2. Highest Profit Category:")
print(category_profit.idxmax())

# 3. Highest sales region
print("\n3. Highest Sales Region:")
print(region_sales.idxmax())

# 4. Highest sales month
print("\n4. Highest Sales Month:")
print(monthly_sales.idxmax())

# 5. Best customer segment
print("\n5. Best Customer Segment:")
print(segment_sales.idxmax())

# 6. Best selling product
print("\n6. Best Selling Product:")
print(product_sales.idxmax())

# 7. Overall profit margin
profit_margin = (total_profit / total_sales) * 100

print("\n7. Overall Profit Margin:")
print(round(profit_margin, 2), "%")

# Final conclusion
print("\n========== FINAL CONCLUSION ==========")

print("Retail Sales Data Analysis completed.")
print("Total Sales:", round(total_sales, 2))
print("Total Profit:", round(total_profit, 2))
print("Total Orders:", total_orders)

print("\nAnalysis successfully completed!")