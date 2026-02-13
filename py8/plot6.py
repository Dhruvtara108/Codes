import pandas as pd
import matplotlib.pyplot as plt

data = pd.read_csv("company_sales_data.csv")

plt.bar(data['month_number'], data['bathingsoap'])

plt.xlabel("Month Number")
plt.ylabel("Bathing Soap Units Sold")
plt.title("Bathing Soap Sales Data")

# Save plot to disk
plt.savefig("bathing_soap_sales.png")

plt.show()
