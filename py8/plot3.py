import pandas as pd
import matplotlib.pyplot as plt

data = pd.read_csv("company_sales_data.csv")

months = data['month_number']

plt.plot(months, data['facecream'], label='Face Cream')
plt.plot(months, data['facewash'], label='Face Wash')
plt.plot(months, data['toothpaste'], label='Toothpaste')
plt.plot(months, data['bathingsoap'], label='Bathing Soap')
plt.plot(months, data['shampoo'], label='Shampoo')
plt.plot(months, data['moisturizer'], label='Moisturizer')

plt.xlabel("Month Number")
plt.ylabel("Units Sold")
plt.legend()
plt.title("Product Sales Data")

plt.show()
