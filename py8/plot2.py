import pandas as pd
import matplotlib.pyplot as plt

data = pd.read_csv("company_sales_data.csv")

plt.plot(
    data['month_number'],
    data['total_profit'],
    linestyle='dotted',
    color='red',
    marker='o',
    linewidth=2,
    label='Profit'
)

plt.xlabel("Month Number")
plt.ylabel("Sold Units Number")
plt.legend(loc='lower right')

plt.show()
