import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import PolynomialFeatures
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, mean_absolute_error

data = pd.read_csv("global_gdp_inflation_2000_2024.csv")

data = data.select_dtypes(include=['number'])
data = data.fillna(data.mean())

X = data.iloc[:, :-1]
y = data.iloc[:, -1]

poly = PolynomialFeatures(degree=2)
X_poly = poly.fit_transform(X)

X_train,X_test,y_train,y_test = train_test_split(X_poly,y,test_size=0.2)

model = LinearRegression()
model.fit(X_train,y_train)

pred = model.predict(X_test)

print("Polynomial Regression")
print("MSE:",mean_squared_error(y_test,pred))
print("MAE:",mean_absolute_error(y_test,pred))