import pandas as pd
import matplotlib.pyplot as plt

data = pd.read_csv("company_sales_data.csv")

# First subplot
plt.subplot(2, 1, 1)
plt.plot(data['month_number'], data['bathingsoap'])
plt.title("Bathing Soap Sales")

# Second subplot
plt.subplot(2, 1, 2)
plt.plot(data['month_number'], data['facewash'])
plt.title("Facewash Sales")

plt.tight_layout()
plt.show()
