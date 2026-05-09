import pandas as pd

# Load dataset
df = pd.read_csv("esports_player_performance_tournament_analytics.csv")

# Check missing values
print("Missing values:\n")
print(df.isnull().sum())

# Mean imputation for numeric columns
num_cols = df.select_dtypes(include=['int64','float64']).columns
df[num_cols] = df[num_cols].fillna(df[num_cols].mean())

# Drop rows with null values
df = df.dropna()

print("\nDataset shape after treatment:", df.shape)