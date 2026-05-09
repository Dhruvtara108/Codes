import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
from scipy.stats import skew

# Load dataset
df = pd.read_csv("global_gdp_inflation_2000_2024.csv")

# Numeric column for analysis
column = "GDP_Growth_Percent"

# Histogram + KDE
sns.histplot(df[column].dropna(), kde=True)
plt.title("Histogram with KDE")
plt.show()

# Boxplot
sns.boxplot(x=df[column].dropna())
plt.title("Box Plot")
plt.show()

# Skewness calculation
print("Skewness:", skew(df[column].dropna()))