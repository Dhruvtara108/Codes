import pandas as pd

# Load dataset
df = pd.read_csv("global_gdp_inflation_2000_2024.csv")

# Set meaningful target variable
target_column = "GDP_Growth_Percent"

# Independent & Dependent variables
y = df[target_column]
X = df.drop(target_column, axis=1)

print("Target column:", target_column)
print("Independent variables shape:", X.shape)
print("Dependent variable shape:", y.shape)