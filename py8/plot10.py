import pandas as pd
import matplotlib.pyplot as plt

data = pd.read_csv("company_sales_data.csv")

months = data['month_number']

plt.stackplot(
    months,
    data['facecream'],
    data['facewash'],
    data['toothpaste'],
    data['bathingsoap'],
    data['shampoo'],
    data['moisturizer'],
    labels=['Face Cream','Face Wash','Toothpaste','Soap','Shampoo','Moisturizer']
)

plt.xlabel("Month Number")
plt.ylabel("Units Sold")
plt.title("All Product Sales Stack Plot")
plt.legend()

plt.show()
