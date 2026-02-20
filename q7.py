import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from scipy.stats import skew

df = pd.read_csv("esports_player_performance_tournament_analytics.csv")

# Choose a numeric column
column = 'performance_score'

# Histogram + KDE
sns.histplot(df[column], kde=True)
plt.title("Histogram with KDE")
plt.show()

# Box Plot
sns.boxplot(x=df[column])
plt.title("Box Plot")
plt.show()

# Skewness
print("Skewness:", skew(df[column]))