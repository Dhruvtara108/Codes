import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

df = pd.read_csv("esports_player_performance_tournament_analytics.csv")

# Scatter plot (two continuous variables)
sns.scatterplot(x='kills', y='performance_score', data=df)
plt.title("Kills vs Performance Score")
plt.show()

# Pearson correlation
corr = df['kills'].corr(df['performance_score'])
print("Pearson Correlation:", corr)

# Violin plot
sns.violinplot(x='match_outcome', y='performance_score', data=df)
plt.title("Performance by Match Outcome")
plt.show()