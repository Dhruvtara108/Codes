import pandas as pd
import matplotlib.pyplot as plt

data = pd.read_csv("company_sales_data.csv")

plt.hist(data['total_profit'])

plt.title("Total Profit Distribution")
plt.xlabel("Profit Range")
plt.ylabel("Frequency")

plt.show()
