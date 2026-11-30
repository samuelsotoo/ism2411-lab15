import pandas as pd

"--- Exercise 1 ---"
df = pd.read_csv("data/clean_sales.csv")

print(df.groupby("region")["revenue"].sum().reset_index())

df["order_date"] = pd.to_datetime(df["order_date"])
df["month"] = df["order_date"].dt.month

print(df.info())

by_region = df.groupby("region").agg({"revenue": "sum", "order_id": "count"}).reset_index()

by_region["aov"] = by_region["revenue"] / by_region["order_id"] # calculating average order value (aov)

print(by_region.sort_values("aov", ascending=False))


by_region = (df.groupby("region")['revenue'].sum()
             .reset_index().sort_values('revenue', ascending=False))

print(by_region)

import matplotlib.pyplot as plt  # pyright: ignore[reportMissingModuleSource]
plt.figure(figsize=(10, 5))
plt.bar(by_region['region'], by_region['revenue'],
        color='#006747')
plt.title("Total Revenue by Region")
plt.ylabel('Revenue ($)')
plt.xlabel('Region')
plt.tight_layout()
plt.savefig("charts/q1_revenue_by_region.png", dpi=150)
plt.show()