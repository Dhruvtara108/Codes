import pandas as pd

df = pd.read_csv("esports_player_performance_tournament_analytics.csv")

# Example dependent variable
y = df['performance_score']

# Independent variables
X = df.drop('performance_score', axis=1)

print("Independent variables shape:", X.shape)
print("Dependent variable shape:", y.shape)