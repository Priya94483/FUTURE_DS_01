
import pandas as pd

df = pd.read_csv("Dataset/superstore_cleaned.csv")

bookcases = df[df["Sub-Category"] == "Bookcases"].copy()

bookcases["Discount Group"] = pd.cut(
    bookcases["Discount"],
    bins=[-0.01, 0, 0.2, 0.4, 0.6, 1],
    labels=[
        "No Discount",
        "Low Discount",
        "Medium Discount",
        "High Discount",
        "Very High Discount"
    ]
)

discount_analysis = bookcases.groupby(
    "Discount Group",
    observed=False
).agg({
    "Sales": "sum",
    "Profit": "sum",
    "Quantity": "sum"
})

print("BOOKCASES DISCOUNT ANALYSIS")
print(discount_analysis)

discount_analysis.to_csv(
    "Reports/bookcases_discount_analysis.csv"
)

print("\nDISCOUNT ANALYSIS COMPLETED")
