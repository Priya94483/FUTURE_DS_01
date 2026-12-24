
import pandas as pd
import matplotlib.pyplot as plt
import os

df = pd.read_csv(
    "Dataset/superstore_cleaned.csv",
    parse_dates=["Order Date", "Ship Date"]
)

os.makedirs("Visualizations", exist_ok=True)

# 1. Sales by Category

category_sales = df.groupby("Category")["Sales"].sum()

plt.figure(figsize=(8, 5))
category_sales.plot(kind="bar")

plt.title("Sales by Product Category")
plt.xlabel("Category")
plt.ylabel("Total Sales")
plt.xticks(rotation=0)
plt.tight_layout()

plt.savefig("Visualizations/sales_by_category.png")
plt.show()


# 2. Sales by Region

region_sales = df.groupby("Region")["Sales"].sum()

plt.figure(figsize=(8, 5))
region_sales.plot(kind="bar")

plt.title("Sales by Region")
plt.xlabel("Region")
plt.ylabel("Total Sales")
plt.xticks(rotation=0)
plt.tight_layout()

plt.savefig("Visualizations/sales_by_region.png")
plt.show()


# 3. Profit by Region

region_profit = df.groupby("Region")["Profit"].sum()

plt.figure(figsize=(8, 5))
region_profit.plot(kind="bar")

plt.title("Profit by Region")
plt.xlabel("Region")
plt.ylabel("Total Profit")
plt.xticks(rotation=0)
plt.tight_layout()

plt.savefig("Visualizations/profit_by_region.png")
plt.show()


# 4. Monthly Sales Trend

df["Month"] = df["Order Date"].dt.to_period("M")

monthly_sales = df.groupby("Month")["Sales"].sum()

plt.figure(figsize=(12, 5))
monthly_sales.plot(kind="line", marker="o")

plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Total Sales")
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig("Visualizations/monthly_sales_trend.png")
plt.show()

print("ALL CHARTS CREATED SUCCESSFULLY")
