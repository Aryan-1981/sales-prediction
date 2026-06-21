import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("dataset/advertising.csv")

# Remove useless column
df = df.drop("Unnamed: 0", axis=1)

print(df.head())

# Correlation Heatmap
plt.figure(figsize=(8,6))
sns.heatmap(df.corr(), annot=True)

plt.title("Correlation Heatmap")
plt.savefig("report/heatmap.png")
plt.close()

# TV vs Sales
plt.figure(figsize=(8,6))
sns.scatterplot(x=df["TV"], y=df["Sales"])

plt.title("TV Advertising vs Sales")
plt.savefig("report/tv_vs_sales.png")
plt.close()

# Radio vs Sales
plt.figure(figsize=(8,6))
sns.scatterplot(x=df["Radio"], y=df["Sales"])

plt.title("Radio Advertising vs Sales")
plt.savefig("report/radio_vs_sales.png")
plt.close()

# Newspaper vs Sales
plt.figure(figsize=(8,6))
sns.scatterplot(x=df["Newspaper"], y=df["Sales"])

plt.title("Newspaper Advertising vs Sales")
plt.savefig("report/newspaper_vs_sales.png")
plt.close()

print("EDA Completed Successfully")