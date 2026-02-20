import pandas as pd
from sklearn.model_selection import train_test_split

# Load dataset
df = pd.read_csv("global_gdp_inflation_2000_2024.csv")

# Target variable
y = df['GDP_Growth_Percent']

# Independent variables
X = df.drop('GDP_Growth_Percent', axis=1)

# Encode categorical columns
X = pd.get_dummies(X, drop_first=True)

# Train-Test Split (80:20)
X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.2,
    random_state=0
)

print("Training set shape:", X_train.shape)
print("Testing set shape:", X_test.shape)