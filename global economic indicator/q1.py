import pandas as pd

df = pd.read_csv("global_gdp_inflation_2000_2024.csv")

print("First 5 rows:\n", df.head())
print("\nDataset shape:", df.shape)
print("\nColumns:", df.columns)
print("\nDataset info:")
print(df.info())