import pandas as pd
import matplotlib.pyplot as plt

data = pd.read_csv("company_sales_data.csv")

plt.scatter(data['month_number'], data['toothpaste'])

plt.title("Toothpaste Sales Data")
plt.xlabel("Month Number")
plt.ylabel("Toothpaste Units Sold")

plt.show()
