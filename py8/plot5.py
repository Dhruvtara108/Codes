import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

data = pd.read_csv("company_sales_data.csv")

months = data['month_number']
width = 0.4

plt.bar(months - width/2, data['facecream'], width=width, label='Face Cream')
plt.bar(months + width/2, data['facewash'], width=width, label='Face Wash')

plt.xlabel("Month Number")
plt.ylabel("Units Sold")
plt.title("Face Cream vs Face Wash Sales")
plt.legend()

plt.show()
