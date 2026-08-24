import pandas as pd

# Load dataset
df = pd.read_csv("ecommerce_sales_data.csv", parse_dates=["Order_Date"])

print("\n--- DATA PREVIEW ---")
print(df.head())

print("\n--- DATA INFO ---")
print(df.info())

print("\n--- MISSING VALUES ---")
print(df.isnull().sum())

# Basic KPIs
print("\n--- KEY METRICS ---")
print("Total Orders:", df["Order_ID"].nunique())
print("Total Sales: ₹{:,.2f}".format(df["Sales"].sum()))
print("Average Order Value: ₹{:,.2f}".format(df.groupby("Order_ID")["Sales"].sum().mean()))

# Sales by category
category_sales = df.groupby("Category")["Sales"].sum().sort_values(ascending=False)
print("\n--- SALES BY CATEGORY ---")
print(category_sales)

# Sales by region
region_sales = df.groupby("Region")["Sales"].sum().sort_values(ascending=False)
print("\n--- SALES BY REGION ---")
print(region_sales)

# Top products
top_products = df.groupby("Product").agg(
    Total_Sales=("Sales", "sum"),
    Total_Quantity=("Quantity", "sum")
).sort_values("Total_Sales", ascending=False).head(5)
print("\n--- TOP 5 PRODUCTS ---")
print(top_products)

# Monthly sales trend
df["Month"] = df["Order_Date"].dt.to_period("M").astype(str)
monthly_sales = df.groupby("Month")["Sales"].sum()
print("\n--- MONTHLY SALES ---")
print(monthly_sales)

# Payment method analysis
payment_sales = df.groupby("Payment_Method")["Sales"].sum().sort_values(ascending=False)
print("\n--- PAYMENT METHOD SALES ---")
print(payment_sales)

# Order status
status_count = df["Order_Status"].value_counts()
print("\n--- ORDER STATUS ---")
print(status_count)

# Save summary files
category_sales.to_csv("sales_by_category.csv")
region_sales.to_csv("sales_by_region.csv")
top_products.to_csv("top_products.csv")
monthly_sales.to_csv("monthly_sales.csv")

print("\nAnalysis completed successfully!")
