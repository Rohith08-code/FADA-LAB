import pandas as pd
import numpy as np
import time

# 1. Load dataset
df = pd.read_csv("sales.csv")

# 2. Inspect dataset
print("First 5 Rows:")
print(df.head())

print("\nDataset Information:")
df.info()

print("\nMissing Values:")
print(df.isnull().sum())

# 3. Remove duplicate rows
df = df.drop_duplicates()

# 4. Handle missing values
df["Quantity"] = pd.to_numeric(df["Quantity"], errors="coerce")
df["Price"] = pd.to_numeric(df["Price"], errors="coerce")

df["Quantity"] = df["Quantity"].fillna(0)
df["Price"] = df["Price"].fillna(df["Price"].median())
df["Product"] = df["Product"].fillna("Unknown")

# 5. Correct data types
df["Quantity"] = df["Quantity"].astype(int)
df["Price"] = df["Price"].astype(float)

# 6. Calculate total sales
df["Total"] = df["Quantity"] * df["Price"]

# 7. Filter data
print("\nSales above 1000:")
print(df[df["Total"] > 1000])

# 8. Sort data
print("\nSorted Sales:")
print(df.sort_values("Total", ascending=False))

# 9. Group and aggregate
print("\nTotal Sales by Product:")
print(df.groupby("Product")["Total"].sum())

# 10. NumPy vectorization vs Python loop
quantities = np.arange(1, 1000001)
price = 50

start = time.perf_counter()
numpy_result = quantities * price
numpy_time = time.perf_counter() - start

start = time.perf_counter()
loop_result = []

for q in quantities:
    loop_result.append(q * price)
loop_time = time.perf_counter() - start
print("\nNumPy Time:", numpy_time)
print("Python Loop Time:", loop_time)
print("Results Match:", np.array_equal(numpy_result, loop_result))
# 11. Save cleaned dataset
df.to_csv("cleaned_sales.csv", index=False)
print("\nData cleaned and saved successfully!")
“””
FILENAME: sales.csv”””
OrderID,Product,Quantity,Price
101,Laptop,2,50000
102,Mouse,5,500
103,Keyboard,3,1000
104,Monitor,2,12000
105,Laptop,1,50000
106,Mouse,,500
107,Keyboard,4,
108,Monitor,1,12000
109,Laptop,2,50000
109,Laptop,2,50000
110,,3,700 “””
