# Simple data cleaning example using pandas
# Install pandas first if needed: pip install pandas
import pandas as pd

data = {
    "Name": ["Riya", "Aman", "Riya", None],
    "Age": [21, 22, 21, 24],
    "Score": [85, None, 85, 90]
}

df = pd.DataFrame(data)
print("Original data:")
print(df)

# Remove duplicate rows
df = df.drop_duplicates()

# Fill missing numeric values with the column median
df["Score"] = df["Score"].fillna(df["Score"].median())

# Remove rows with missing names
df = df.dropna(subset=["Name"])

print("\nCleaned data:")
print(df)
