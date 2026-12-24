
import pandas as pd
import os

df = pd.read_csv(
    "Dataset/superstore_cleaned.csv",
    parse_dates=["Order Date", "Ship Date"]
)

os.makedirs("Reports", exist_ok=True)

print("EXPLORATORY DATA ANALYSIS")

print("\n1. OVERALL BUSINESS PERFORMANCE")

total_sales = df["Sales"].sum()
total_profit = df["Profit"].sum()
total_quantity = df["Quantity"].sum()
total_orders = df["Order ID"].nunique()
total_customers = df["Customer ID"].nunique()

average_order_value = total_sales / total_orders
profit_margin = (total_profit / total_sales) * 100

print("Total Sales:", round(total_sales, 2))
print("Total Profit:", round(total_profit, 2))
print("Total Quantity:", total_quantity)
print("Total Orders:", total_orders)
print("Total Customers:", total_customers)
print("Average Order Value:", round(average_order_value, 2))
print("Profit Margin:", round(profit_margin, 2), "%")

print("\n2. SALES BY CATEGORY")

category_sales = df.groupby("Category")["Sales"].sum()
print(category_sales.sort_values(ascending=False))

print("\n3. PROFIT BY REGION")

region_profit = df.groupby("Region")["Profit"].sum()
print(region_profit.sort_values(ascending=False))

print("\n4. SALES BY CUSTOMER SEGMENT")

segment_sales = df.groupby("Segment")["Sales"].sum()
print(segment_sales.sort_values(ascending=False))

print("\n5. TOP 5 PRODUCTS")

top_products = df.groupby("Product Name")["Sales"].sum()
print(top_products.sort_values(ascending=False).head(5))

print("\n6. MONTHLY SALES")

df["Month"] = df["Order Date"].dt.to_period("M")

monthly_sales = df.groupby("Month")["Sales"].sum()
print(monthly_sales)

print("\nEDA COMPLETED SUCCESSFULLY")

category_sales.to_csv("Reports/category_sales.csv")
region_profit.to_csv("Reports/region_profit.csv")
segment_sales.to_csv("Reports/segment_sales.csv")
top_products.to_csv("Reports/product_sales.csv")
monthly_sales.to_csv("Reports/monthly_sales.csv")
