import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("global_gdp_inflation_2000_2024.csv")

# Select numeric columns
num_df = df.select_dtypes(include=['int64', 'float64'])

# Pair Plot
sns.pairplot(num_df.dropna())
plt.show()

# Correlation Heatmap
plt.figure(figsize=(10, 8))
sns.heatmap(num_df.corr(), annot=True, cmap="coolwarm")
plt.title("Correlation Heatmap")
plt.show()