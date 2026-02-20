import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

df = pd.read_csv("esports_player_performance_tournament_analytics.csv")

# Select only numeric columns
num_df = df.select_dtypes(include=['int64', 'float64'])

# Pair Plot
sns.pairplot(num_df)
plt.show()

# Correlation Heatmap
plt.figure(figsize=(10,8))
sns.heatmap(num_df.corr(), annot=True, cmap="coolwarm")
plt.title("Correlation Heatmap")
plt.show()