
import pandas as pd

df = pd.read_csv("Dataset/superstore_cleaned.csv")

bookcases = df[df["Sub-Category"] == "Bookcases"]

print("BOOKCASES PERFORMANCE ANALYSIS")

print("\nTotal Sales:")
print(round(bookcases["Sales"].sum(), 2))

print("\nTotal Profit:")
print(round(bookcases["Profit"].sum(), 2))

print("\nAverage Discount:")
print(round(bookcases["Discount"].mean(), 3))

print("\nTotal Quantity Sold:")
print(bookcases["Quantity"].sum())

print("\nProfit by Product:")
product_profit = bookcases.groupby("Product Name")["Profit"].sum()

print(product_profit.sort_values())

print("\nBookcases Analysis Completed")
