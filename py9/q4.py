import pandas as pd
from sklearn.preprocessing import LabelEncoder

df = pd.read_csv("esports_player_performance_tournament_analytics.csv")

# Label Encoding example
le = LabelEncoder()
df['team_name_encoded'] = le.fit_transform(df['team_name'])

print(df[['team_name', 'team_name_encoded']].head())

# One-Hot Encoding example
df_encoded = pd.get_dummies(df, columns=['player_role'])

print(df_encoded.head())