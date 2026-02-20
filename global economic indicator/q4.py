import pandas as pd
from sklearn.preprocessing import LabelEncoder

# Load dataset
df = pd.read_csv("global_gdp_inflation_2000_2024.csv")

# ----------------------
# Label Encoding
# ----------------------
le = LabelEncoder()
df['Country_encoded'] = le.fit_transform(df['Country'])

print("Label Encoding Example:\n")
print(df[['Country', 'Country_encoded']].head())

# ----------------------
# One-Hot Encoding
# ----------------------
df_encoded = pd.get_dummies(df, columns=['Data_Type'], drop_first=True)

print("\nOne-Hot Encoding Example:\n")
print(df_encoded.head())