import pandas as pd
import matplotlib.pyplot as plt

# Load data
data = pd.read_csv("company_sales_data.csv")

# Plot total profit line graph
plt.plot(data['month_number'], data['total_profit'])
plt.title("Total Profit per Month")
plt.xlabel("Month")
plt.ylabel("Total Profit")

plt.show()
