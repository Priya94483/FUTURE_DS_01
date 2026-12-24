
import pandas as pd
import os

df = pd.read_csv("Dataset/superstore_cleaned.csv")

os.makedirs("Reports", exist_ok=True)

print("BUSINESS INSIGHTS AND RECOMMENDATIONS")

# 1. Overall performance
total_sales = df["Sales"].sum()
total_profit = df["Profit"].sum()

print("\n1. OVERALL PERFORMANCE")
print("Total Sales:", round(total_sales, 2))
print("Total Profit:", round(total_profit, 2))

# 2. Sales and profit by category
category_analysis = df.groupby("Category").agg({
    "Sales": "sum",
    "Profit": "sum"
})

print("\n2. CATEGORY PERFORMANCE")
print(category_analysis.sort_values("Sales", ascending=False))

# 3. Profit by sub-category
subcategory_profit = df.groupby("Sub-Category")["Profit"].sum()

print("\n3. PROFIT BY SUB-CATEGORY")
print(subcategory_profit.sort_values(ascending=False))

# 4. Loss-making sub-categories
loss_categories = subcategory_profit[subcategory_profit < 0]

print("\n4. LOSS-MAKING SUB-CATEGORIES")
print(loss_categories)

# 5. Top 5 products by profit
product_profit = df.groupby("Product Name")["Profit"].sum()

print("\n5. TOP 5 PRODUCTS BY PROFIT")
print(product_profit.sort_values(ascending=False).head(5))

# 6. Bottom 5 products by profit
print("\n6. BOTTOM 5 PRODUCTS BY PROFIT")
print(product_profit.sort_values().head(5))

# 7. Average discount by category
average_discount = df.groupby("Category")["Discount"].mean()

print("\n7. AVERAGE DISCOUNT BY CATEGORY")
print(average_discount)

# 8. Sales by region
region_sales = df.groupby("Region")["Sales"].sum()

print("\n8. REGIONAL SALES PERFORMANCE")
print(region_sales.sort_values(ascending=False))

# Save analysis results
category_analysis.to_csv("Reports/category_performance.csv")
subcategory_profit.to_csv("Reports/subcategory_profit.csv")
loss_categories.to_csv("Reports/loss_making_subcategories.csv")
product_profit.sort_values(ascending=False).head(5).to_csv(
    "Reports/top_5_products_by_profit.csv"
)
product_profit.sort_values().head(5).to_csv(
    "Reports/bottom_5_products_by_profit.csv"
)

print("\nBUSINESS ANALYSIS COMPLETED SUCCESSFULLY")
