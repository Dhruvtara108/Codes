import pandas as pd

df = pd.read_csv("global_gdp_inflation_2000_2024.csv")

# Check missing values
print("Missing values:\n")
print(df.isnull().sum())

# Mean imputation for numeric columns
num_cols = df.select_dtypes(include=['int64', 'float64']).columns
df[num_cols] = df[num_cols].fillna(df[num_cols].mean())

# Drop remaining nulls
df = df.dropna()

print("\nDataset shape after treatment:", df.shape)