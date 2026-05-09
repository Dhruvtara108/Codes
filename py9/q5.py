import pandas as pd
from sklearn.model_selection import train_test_split

df = pd.read_csv("esports_player_performance_tournament_analytics.csv")

X = df.drop('performance_score', axis=1)
y = df['performance_score']

# Convert categorical variables using get_dummies
X = pd.get_dummies(X, drop_first=True)

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=0
)

print("Training set shape:", X_train.shape)
print("Testing set shape:", X_test.shape)