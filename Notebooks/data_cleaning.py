
import pandas as pd

df = pd.read_csv(
    "Dataset/Sample - Superstore.csv",
    encoding="latin-1"
)

print("ORIGINAL DATASET")
print("Rows:", df.shape[0])
print("Columns:", df.shape[1])

df_clean = df.copy()

# Remove extra spaces from column names
df_clean.columns = df_clean.columns.str.strip()

# Remove duplicate records
df_clean = df_clean.drop_duplicates()

# Remove extra spaces from text columns
for column in df_clean.select_dtypes(include="object").columns:
    df_clean[column] = df_clean[column].str.strip()

# Convert date columns
df_clean["Order Date"] = pd.to_datetime(
    df_clean["Order Date"],
    errors="coerce"
)

df_clean["Ship Date"] = pd.to_datetime(
    df_clean["Ship Date"],
    errors="coerce"
)

# Check missing values
print("\nMISSING VALUES AFTER CLEANING")
print(df_clean.isnull().sum())

# Check duplicate records
print("\nDUPLICATE RECORDS AFTER CLEANING")
print(df_clean.duplicated().sum())

# Save cleaned dataset
df_clean.to_csv(
    "Dataset/superstore_cleaned.csv",
    index=False
)

print("\nCLEANED DATASET")
print("Rows:", df_clean.shape[0])
print("Columns:", df_clean.shape[1])

print("\nDATA CLEANING COMPLETED SUCCESSFULLY")
