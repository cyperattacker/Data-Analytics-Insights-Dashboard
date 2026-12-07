
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# ==================================
# DATA ANALYTICS PROJECT
# ==================================

# Sample sales dataset
data = {
    "Product": [
        "Laptop", "Phone", "Tablet", "Headphones",
        "Monitor", "Keyboard", "Mouse", "Laptop",
        "Phone", "Tablet"
    ],
    "Category": [
        "Electronics", "Electronics", "Electronics",
        "Accessories", "Electronics", "Accessories",
        "Accessories", "Electronics", "Electronics",
        "Electronics"
    ],
    "Sales": [
        1200, 850, 600, 150, 400, 80, 45, 1400, 950, 700
    ],
    "Quantity": [2, 3, 2, 5, 2, 4, 6, 2, 3, 2]
}

df = pd.DataFrame(data)

# Calculate revenue
df["Revenue"] = df["Sales"] * df["Quantity"]

# ==================================
# ANALYSIS
# ==================================

total_revenue = df["Revenue"].sum()
total_products = len(df)
average_sales = df["Sales"].mean()
best_product = df.loc[df["Revenue"].idxmax(), "Product"]

print("\n===== SALES ANALYTICS REPORT =====")
print(f"Total Revenue: ${total_revenue:,.2f}")
print(f"Total Products: {total_products}")
print(f"Average Sales: ${average_sales:,.2f}")
print(f"Best Performing Product: {best_product}")

print("\n===== PRODUCT SUMMARY =====")
print(df.groupby("Product")["Revenue"].sum())

# ==================================
# DATA VISUALIZATION
# ==================================

product_revenue = df.groupby("Product")["Revenue"].sum()

plt.figure(figsize=(10, 6))
product_revenue.sort_values().plot(
    kind="barh",
    title="Revenue by Product"
)

plt.xlabel("Revenue ($)")
plt.ylabel("Product")
plt.tight_layout()
plt.savefig("revenue_chart.png")
plt.show()

# ==================================
# NUMPY STATISTICS
# ==================================

sales_array = np.array(df["Sales"])

print("\n===== STATISTICS =====")
print("Maximum Sale:", np.max(sales_array))
print("Minimum Sale:", np.min(sales_array))
print("Standard Deviation:", np.std(sales_array))
print("Median Sales:", np.median(sales_array))

print("\nAnalysis completed successfully!")
