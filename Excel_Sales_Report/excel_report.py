import pandas as pd
from pathlib import Path

# Read Excel file
file_path = Path(__file__).parent / "sales.csv"
df = pd.read_csv(file_path)

# Calculate total sales
df["Total"] = df["Quantity"] * df["Price"]

# Calculate total revenue
total_sales = df["Total"].sum()

# Sales by product
sales_by_product = df.groupby("Product")["Total"].sum().sort_values(ascending=False)

# Display results
print("Total Sales:", total_sales)

print("\nSales by Product:")
print(sales_by_product)
# Save sales report
report_path = Path(__file__).parent / "sales_report.csv"
sales_by_product.to_csv(report_path)

print("\nSales report saved successfully!")
