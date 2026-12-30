import pandas as pd
from pathlib import Path

# Read sales data
file_path = Path(__file__).parent / "sales.csv"
df = pd.read_csv(file_path)

# Calculate total for each sale
df["Total"] = df["Quantity"] * df["Price"]

# Calculate total sales
total_sales = df["Total"].sum()

# Calculate total quantity
total_quantity = df["Quantity"].sum()

# Calculate sales by product
sales_by_product = df.groupby("Product")["Total"].sum().sort_values(ascending=False)
sales_by_city = df.groupby("City")["Total"].sum()
best_product = sales_by_product.idxmax()
best_city = sales_by_city.idxmax()
# Display results
print("Sales Data:")
print(df) 

print("\nTotal Sales:", total_sales)

print("\nTotal Quantity Sold:", total_quantity)

print("\nSales by Product:")
print(sales_by_product) 
print("\nSales by City:")
print(sales_by_city)
print("\nBest Selling Product:", best_product)
print("Best Sales City:", best_city)
sales_by_product.to_csv(Path(__file__).parent / "product_sales_report.csv")
sales_by_city.to_csv(Path(__file__).parent / "city_sales_report.csv")
