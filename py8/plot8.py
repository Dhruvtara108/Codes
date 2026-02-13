import pandas as pd
import matplotlib.pyplot as plt

data = pd.read_csv("company_sales_data.csv")

# Sum sales for each product (excluding month_number)
total_sales = data.iloc[:, 1:].sum()

plt.pie(total_sales, labels=total_sales.index, autopct='%1.1f%%')
plt.title("Total Sales Distribution Per Product")

plt.show()
