import pandas as pd

# Load dataset
df = pd.read_csv("sales_data.csv", encoding="latin1")
df["sales"] = pd.to_numeric(df["sales"], errors="coerce")
df["profit"] = pd.to_numeric(df["profit"], errors="coerce")

# Basic Information
print("Dataset Shape:")
print(df.shape)

print("\nColumns:")
print(df.columns)

print("\nMissing Values:")
print(df.isnull().sum())

# Total Sales
total_sales = df["sales"].sum()
print("\nTotal Sales:", round(total_sales, 2))

# Total Profit
total_profit = df["profit"].sum()
print("Total Profit:", round(total_profit, 2))

# Top Categories
print("\nSales by Category:")
print(df.groupby("category")["sales"].sum().sort_values(ascending=False))

# Top Regions
print("\nSales by Region:")
print(df.groupby("region")["sales"].sum().sort_values(ascending=False))
# Convert columns to numeric
import matplotlib.pyplot as plt

# Sales by Category Chart
category_sales = df.groupby("category")["sales"].sum().sort_values(ascending=False)

plt.figure(figsize=(8, 5))
category_sales.plot(kind="bar")
plt.title("Sales by Category")
plt.xlabel("Category")
plt.ylabel("Sales")
plt.tight_layout()
plt.savefig("sales_by_category.png")
plt.show()

# Profit by Region Chart
region_profit = df.groupby("region")["profit"].sum().sort_values(ascending=False)

plt.figure(figsize=(10, 5))
region_profit.plot(kind="bar")
plt.title("Profit by Region")
plt.xlabel("Region")
plt.ylabel("Profit")
plt.tight_layout()
plt.savefig("profit_by_region.png")
plt.show()