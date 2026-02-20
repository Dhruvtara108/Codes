import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
from scipy.stats import skew

df = pd.read_csv("global_gdp_inflation_2000_2024.csv")

# Choose numeric column
column = "GDP_Growth_Percent"

# Histogram with KDE
sns.histplot(df[column].dropna(), kde=True)
plt.title("Histogram with KDE")
plt.show()

# Boxplot
sns.boxplot(x=df[column].dropna())
plt.title("Boxplot")
plt.show()

# Skewness
print("Skewness:", skew(df[column].dropna()))