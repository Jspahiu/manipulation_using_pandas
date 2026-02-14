import pandas as pd
import numpy as np

# Create dictionary (empty cells = None)
data = {
    "Id": [1, 2, 3, 4],
    "Name": ["Pankaj", "Meghna", "David", "Lisa"],
    "Role": ["CEO", np.nan, np.nan, np.nan],
    "Salary": [100, 200, np.nan, np.nan]
}

# Create DataFrame
df = pd.DataFrame(data)

print("Original DataFrame:")
print(df)
print()

# Print first 2 and last 2 rows
print("First 2 rows:")
print(df.head(2))
print()

print("Last 2 rows:")
print(df.tail(2))
print()

# Total number of null values
print("Total null values in DataFrame:")
print(df.isnull().sum().sum())
print()

# Data information
print("DataFrame Info:")
df.info()
print()

# Drop rows with null values
df_no_null_rows = df.dropna()
print("After dropping rows with null values:")
print(df_no_null_rows)
print()

# Drop columns with null values
df_no_null_cols = df.dropna(axis=1)
print("After dropping columns with null values:")
print(df_no_null_cols)
print()

# Fill null Salary values with 300
df["Salary"] = df["Salary"].fillna(300)

# Fill null Role values with "CEO"
df["Role"] = df["Role"].fillna("CEO")

print("Updated DataFrame after filling null values:")
print(df)
