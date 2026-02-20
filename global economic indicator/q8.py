import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("global_gdp_inflation_2000_2024.csv")

# Scatter plot (GDP vs Inflation)
sns.scatterplot(x='Inflation_Percent', y='GDP_Growth_Percent', data=df)
plt.title("GDP Growth vs Inflation")
plt.show()

# Pearson correlation
corr = df['Inflation_Percent'].corr(df['GDP_Growth_Percent'])
print("Pearson Correlation:", corr)

# Violin plot
sns.violinplot(x='Data_Type', y='GDP_Growth_Percent', data=df)
plt.title("GDP Growth Distribution by Data Type")
plt.show()