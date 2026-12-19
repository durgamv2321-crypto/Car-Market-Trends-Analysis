
import pandas as pd
import matplotlib.pyplot as plt

# Load the car dataset
file_path = "1776311302-P3-Car Market Trends Analysis with Car Dekho Data.csv"

df = pd.read_csv(file_path)

# Display dataset information
print("\nCAR DATASET")
print(df.head())

print("\nDataset shape:")
print(df.shape)

print("\nColumn names:")
print(df.columns.tolist())

print("\nMissing values:")
print(df.isnull().sum())

# Basic numerical analysis
print("\nStatistical summary:")
print(df.describe())

# Display first graph
df["Year"].value_counts().sort_index().plot(kind="bar")

plt.title("Number of Cars by Year")
plt.xlabel("Year")
plt.ylabel("Number of Cars")
plt.tight_layout()
plt.savefig("cars_by_year.png")
plt.show()

# Graph 2: Selling Price vs Kilometers Driven

plt.figure(figsize=(8, 5))

plt.scatter(
    df["Kms_Driven"],
    df["Selling_Price"]
)

plt.title("Selling Price vs Kilometers Driven")
plt.xlabel("Kilometers Driven")
plt.ylabel("Selling Price")

plt.tight_layout()
plt.savefig("selling_price_vs_kms.png")
plt.show()
# Graph 3: Fuel Type Distribution

plt.figure(figsize=(7, 5))

df["Fuel_Type"].value_counts().plot(
    kind="pie",
    autopct="%1.1f%%"
)

plt.title("Fuel Type Distribution")
plt.ylabel("")

plt.tight_layout()
plt.savefig("fuel_type_distribution.png")
plt.show()
# Graph 4: Transmission Distribution

plt.figure(figsize=(7, 5))

df["Transmission"].value_counts().plot(
    kind="bar"
)

plt.title("Manual vs Automatic Cars")
plt.xlabel("Transmission Type")
plt.ylabel("Number of Cars")

plt.tight_layout()
plt.savefig("transmission_distribution.png")
plt.show()

plt.figure(figsize=(7, 5))
df.groupby("Fuel_Type")["Selling_Price"].mean().plot(kind="bar")

plt.title("Average Selling Price by Fuel Type")
plt.xlabel("Fuel Type")
plt.ylabel("Average Selling Price")

plt.tight_layout()
plt.savefig("average_price_by_fuel.png")
plt.show()
plt.figure(figsize=(7, 5))
df.groupby("Seller_Type")["Selling_Price"].mean().plot(kind="bar")

plt.title("Average Selling Price by Seller Type")
plt.xlabel("Seller Type")
plt.ylabel("Average Selling Price")

plt.tight_layout()
plt.savefig("average_price_by_seller.png")
plt.show()