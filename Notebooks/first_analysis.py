import pandas as pd
df = pd.read_csv(
    "Dataset/Sample - Superstore.csv",
    encoding="latin-1"
)
print("FIRST FIVE RECORDS")
print(df.head())
print("\nDATASET SHAPE")
print(df.shape)
print("\nCOLUMN NAMES")
print(df.columns.tolist())
print("\nDATASET INFORMATION")
df.info()
print("\nMISSING VALUES")
print(df.isnull().sum())
print("\nDUPLICATE RECORDS")
print(df.duplicated().sum())

print("\nALL COLUMN NAMES")

for column in df.columns:
    print(column)

print("\nDATASET SHAPE")
print("Rows:", df.shape[0])
print("Columns:", df.shape[1])

print("\nDATA TYPES")
print(df.dtypes)

print("\nMISSING VALUES")
print(df.isnull().sum())

print("\nDUPLICATE ROWS")
print(df.duplicated().sum())

print("\nSTATISTICAL SUMMARY")
print(df.describe())

