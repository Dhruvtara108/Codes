import pandas as pd

df = pd.read_csv("esports_player_performance_tournament_analytics.csv")

print(df.head())
print(df.shape)
print(df.columns)
print(df.info())