import pandas as pd

sales = pd.DataFrame({
    "month": ["Jan", "Feb", "Mar", "Apr", "May", "Jun"],
    "sales_k": [80, 85, 82, 95, 110, 130],
    "sales_products": [400, 420, 410, 450, 500, 550]
})

sales["revenue"] = sales["sales_k"] * 1000
sales["revenue_per_product"] = (
    sales["revenue"] / sales["sales_products"]
)


# part A - Data Analysis table

part_a = sales[
    ["month", "revenue", "sales_products", "revenue_per_product"]
].copy()

part_a.loc[len(part_a)] = [
    "Sum",
    sales["revenue"].sum(),
    sales["sales_products"].sum(),
    "-"
]

part_a.loc[len(part_a)] = [
    "Average",
    sales["revenue"].mean(),
    sales["sales_products"].mean(),
    sales["revenue_per_product"].mean()
]

print(part_a.to_string(index=False))


# Part A Questions

highest_month = sales.loc[
    sales["revenue"].idxmax(), "month"
]

highest_revenue = sales["revenue"].max()

lowest_month = sales.loc[
    sales["revenue"].idxmin(), "month"
]

lowest_revenue = sales["revenue"].min()


print("\nData Analysis Questions")

print("1. Total revenue:")
print(f"${sales['revenue'].sum():,.0f}")

print("\n2. Average revenue per month:")
print(f"${sales['revenue'].mean():,.0f}")

print("\n3. Highest revenue month:")
print(f"{highest_month} - ${highest_revenue:,.0f}")

print("\n4. Lowest revenue month:")
print(f"{lowest_month} - ${lowest_revenue:,.0f}")

print("\n5. Total products sold:")
print(f"{sales['sales_products'].sum():,}")

print("\n6. Average revenue per product:")
print("See 'revenue_per_product' column")

print("\n7. Percentage increase in sales from January to June:")

jan_revenue = sales.loc[
    sales["month"] == "Jan", "revenue"
].iloc[0]

jun_revenue = sales.loc[
    sales["month"] == "Jun", "revenue"
].iloc[0]

increase_percentage = (
    (jun_revenue - jan_revenue) / jan_revenue
) * 100

print(f"{increase_percentage:.2f}%")


#part B - Identifying Trends

part_b = sales[["month", "revenue", "sales_products"]].copy()

part_b["revenue_change"] = part_b["revenue"].diff()
part_b["products_change"] = part_b["sales_products"].diff()

part_b = part_b[
    ["month", "revenue_change", "products_change"]
]

part_b = part_b.rename(columns={
    "revenue_change": "Revenue Change ($)",
    "products_change": "Sales Products Change"
})

part_b = part_b.fillna("-")


print("\nRevenue and Sales changes")
print(part_b.to_string(index=False))


# Part B Questions
print("\nIdentifying Trends Questions")
# 1
revenue_changes = part_b[
    part_b["Revenue Change ($)"] != "-"
]["Revenue Change ($)"]

print("\n1. Did revenue increase consistently every month?")

if (revenue_changes > 0).all():
    print("Yes.")
else:
    print("No. Revenue decreased from February to March.")


# 2
decline_months = part_b[
    part_b["Revenue Change ($)"] != "-"
]

decline_months = decline_months[
    decline_months["Revenue Change ($)"] < 0
]["month"].tolist()

print("\n2. Which month experienced a decline?")
print(", ".join(decline_months))


# 3
march_change = part_b.loc[
    part_b["month"] == "Mar",
    "Revenue Change ($)"
].iloc[0]

feb_revenue = sales.loc[
    sales["month"] == "Feb", "revenue"
].iloc[0]

percentage_change = (
    march_change / feb_revenue
) * 100

print(f"\n3. How much did revenue change between February and March?: ${march_change:,.0f}, {percentage_change:.2f}%")


# 4
jan_products = sales.loc[
    sales["month"] == "Jan", "sales_products"
].iloc[0]

jun_products = sales.loc[
    sales["month"] == "Jun", "sales_products"
].iloc[0]

print(f"\n4. Did products sold increase between January and June? {jun_products > jan_products}")


# 5
jan_avg = sales.loc[
    sales["month"] == "Jan",
    "revenue_per_product"
].iloc[0]

jun_avg = sales.loc[
    sales["month"] == "Jun",
    "revenue_per_product"
].iloc[0]

print("\n5. Did average revenue per product increase?", f"{jun_avg > jan_avg}")

# Part C Business Interpretation
# Revenue and the number of products sold both generally increased from Jan to Jun,
# however both experienced a decline in March.
# Average revenue per product also showed an overall upward trend, but it did not increase at the same rate as total revenue or product sales
