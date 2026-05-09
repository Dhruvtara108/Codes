import pandas as pd
from sklearn.linear_model import LinearRegression

data = pd.read_csv("global_gdp_inflation_2000_2024.csv")

data = data.select_dtypes(include=['number'])
data = data.fillna(data.mean())

X = data.iloc[:, :-1]
y = data.iloc[:, -1]

model = LinearRegression()
model.fit(X,y)

print("Stepwise Regression Approximation")
print("Coefficients:",model.coef_)