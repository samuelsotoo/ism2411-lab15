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

# The top region is South and the revenue is $605,454.95.

"--- Exercise 2 ---"
import calendar

monthly = (df.groupby("month")["revenue"].sum()
             .reindex(range(1, 13), fill_value=0)
             .reset_index())

avg_revenue = monthly["revenue"].mean()
peak = monthly.loc[monthly["revenue"].idxmax()]
pct_above_avg = (peak["revenue"] - avg_revenue) / avg_revenue * 100
peak_month_name = calendar.month_name[int(peak["month"])]

# Print the sentence BEFORE plt.show() so it isn't blocked
sentence = (f"{peak_month_name} is the peak month at ${peak['revenue']:,.2f}, "
            f"which is {pct_above_avg:.1f}% above the monthly average of ${avg_revenue:,.2f}.")
print(sentence)

plt.figure(figsize=(10, 5))
plt.plot(monthly["month"], monthly["revenue"],
         marker="o", color="#006747", linewidth=2)
plt.axhline(avg_revenue, color="gray", linestyle="--", linewidth=1,
            label=f"Monthly average (${avg_revenue:,.0f})")

# Label the peak point with the percentage above average
plt.annotate(f"{peak_month_name}: +{pct_above_avg:.1f}% vs avg",
             xy=(peak["month"], peak["revenue"]),
             xytext=(0, 15), textcoords="offset points",
             ha="center", fontweight="bold")

plt.xticks(range(1, 13), calendar.month_abbr[1:13])
plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Revenue ($)")
plt.legend()
plt.tight_layout()
plt.savefig("charts/q2_monthly_trend.png", dpi=150)
plt.show()

# December is the peak month at $199,684.11, which is 26.5% above the monthly average of $157,883.43.