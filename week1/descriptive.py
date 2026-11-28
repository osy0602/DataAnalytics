import pandas as pd

sales = pd.DataFrame({
    "month":["Jan","Feb","Mar","Apr","May","Jun"],
    "sales_k": [80,85,82,95,110,130],
    "sales_products": [400, 450, 440, 487, 490, 532]
})

average = sales["sales_k"].mean()
highest_sales = sales["sales_k"].max()
highest_index = sales["sales_k"].idxmax()
highest_month = sales.loc[highest_index, "month"]
print("Average sales ($k):", average)
print("Highest sales ($k):", highest_sales)
print("Highest-sales month: ", highest_month)

print("sales DataFrame:")
print(sales)

print("Lowest sales month:", sales.loc[sales["sales_k"].idxmin(), "month"])
print("Sum of sales :", sales["sales_k"].sum(), sales["sales_products"].sum())
print("Average sale price of a product for each month:")
for index, row in sales.iterrows():
    avg_price = (row["sales_k"] * 1000) / row["sales_products"]
    print(f"{row['month']}: ${avg_price:.2f}")