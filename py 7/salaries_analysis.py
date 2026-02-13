import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# 1. Import the dataset
df = pd.read_csv("Salaries.csv")

print("\nDATASET IMPORTED SUCCESSFULLY\n")

# 2. Rows, Columns, First 10, Last 15
print("Rows and Columns:")
print(df.shape)

print("\nFirst 10 rows:")
print(df.head(10))

print("\nLast 15 rows:")
print(df.tail(15))

# 3. Highest & Lowest Salaries (Male & Female Professors)
prof = df[df["rank"] == "Prof"]

male_prof = prof[prof["sex"] == "Male"]
female_prof = prof[prof["sex"] == "Female"]

print("\nMale Professor Highest Salary:")
print(male_prof.loc[male_prof["salary"].idxmax()])

print("\nMale Professor Lowest Salary:")
print(male_prof.loc[male_prof["salary"].idxmin()])

print("\nFemale Professor Highest Salary:")
print(female_prof.loc[female_prof["salary"].idxmax()])

print("\nFemale Professor Lowest Salary:")
print(female_prof.loc[female_prof["salary"].idxmin()])

# 4. Overall Highest & Lowest Salary
print("\nOverall Highest Salary:")
print(df.loc[df["salary"].idxmax()])

print("\nOverall Lowest Salary:")
print(df.loc[df["salary"].idxmin()])

# 5. Replace missing salary with mean of same service
df["salary"] = df.groupby("service")["salary"].transform(
    lambda x: x.fillna(x.mean())
)

# 6. Replace missing phd with mean of same service
df["phd"] = df.groupby("service")["phd"].transform(
    lambda x: x.fillna(x.mean())
)

print("\nMissing values handled successfully.")

# 7. Male vs Female count + Pie chart
gender_count = df["sex"].value_counts()
print("\nMale and Female Count:")
print(gender_count)

plt.figure()
gender_count.plot(kind="pie", autopct="%1.1f%%")
plt.title("Gender Distribution")
plt.ylabel("")
plt.show()

# 8. Rank count + Pie chart
rank_count = df["rank"].value_counts()
print("\nRank Distribution:")
print(rank_count)

plt.figure()
rank_count.plot(kind="pie", autopct="%1.1f%%")
plt.title("Rank Distribution")
plt.ylabel("")
plt.show()

# 9. Senior & Junior employees
print("\nSenior Most Employee:")
print(df.loc[df["service"].idxmax()])

print("\nJunior Most Employee:")
print(df.loc[df["service"].idxmin()])

# 10. Salary Histogram
bins = np.arange(50000, df["salary"].max() + 15000, 15000)

plt.figure()
plt.hist(df["salary"], bins=bins)
plt.xlabel("Salary")
plt.ylabel("Frequency")
plt.title("Salary Histogram")
plt.show()
