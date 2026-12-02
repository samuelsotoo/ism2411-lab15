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

"--- Exercise 3 ---"

median_order = df["revenue"].median()
mean_order = df["revenue"].mean()
skew = df["revenue"].skew()

print(f"Median order size: ${median_order:,.2f}")
print(f"Mean order size: ${mean_order:,.2f}")
print(f"Skewness: {skew:.2f}")

if skew > 0.5:
    shape = "right-skewed"
elif skew < -0.5:
    shape = "left-skewed"
else:
    shape = "approximately symmetric"

print(f"The distribution is {shape} (skewness = {skew:.2f}), with the mean "
      f"(${mean_order:,.2f}) {'above' if mean_order > median_order else 'below'} "
      f"the median (${median_order:,.2f}).")

plt.figure(figsize=(10, 5))
plt.hist(df["revenue"], bins=20, color="#006747", edgecolor="white")
plt.axvline(mean_order, color="red", linestyle="--", linewidth=1.5,
            label=f"Mean (${mean_order:,.0f})")
plt.axvline(median_order, color="black", linestyle="-", linewidth=1.5,
            label=f"Median (${median_order:,.0f})")
plt.title("Distribution of Order Size")
plt.xlabel("Order Revenue ($)")
plt.ylabel("Number of Orders")
plt.legend()
plt.tight_layout()
plt.savefig("charts/q3_order_distribution.png", dpi=150)
plt.show()

# The distribution is right-skewed (skewness = 6.25), with a mean of $409.32 well above the median of $144.99, so an analyst should report the median as the typical order size because a few very large orders inflate the mean.
# Note: a few orders have negative revenue, likely returns.

"--- Exercise 4 ---"

import numpy as np

# Chart choice: a cumulative revenue line chart. The question is about
# concentration, which needs the whole distribution at once: how much revenue the top X% of
# orders hold for every X. A bar chart or pie could only show a few fixed cutoffs, and the
# diagonal "equal share" line lets the viewer see how far revenue is from evenly spread.

# Sort orders from largest to smallest and build the cumulative share of revenue
sorted_rev = df["revenue"].sort_values(ascending=False).reset_index(drop=True)
n = len(sorted_rev)
total_rev = sorted_rev.sum()

order_pct = np.insert(np.arange(1, n + 1) / n * 100, 0, 0)            # x: % of orders
cum_rev_pct = np.insert(sorted_rev.cumsum().values / total_rev * 100, 0, 0)  # y: % of revenue

top_n = int(np.ceil(n * 0.10))
top10_share = sorted_rev.iloc[:top_n].sum() / total_rev * 100
bottom50_share = sorted_rev.iloc[n // 2:].sum() / total_rev * 100
p90 = df["revenue"].quantile(0.90)

print(f"Top 10% of orders ({top_n:,} of {n:,}) = {top10_share:.1f}% of total revenue")
print(f"Bottom 50% of orders = {bottom50_share:.1f}% of total revenue")
print(f"90th percentile order size: ${p90:,.2f}")

plt.figure(figsize=(10, 6))
plt.plot(order_pct, cum_rev_pct, color="#006747", linewidth=2.5, label="Actual cumulative revenue")
plt.plot([0, 100], [0, 100], color="gray", linestyle="--", linewidth=1,
         label="Perfect equality (every order the same size)")

# Mark the top-10% point
plt.scatter([10], [top10_share], color="red", zorder=5)
plt.annotate(f"Top 10% of orders = {top10_share:.1f}% of revenue",
             xy=(10, top10_share), xytext=(25, top10_share - 12),
             arrowprops=dict(arrowstyle="->", color="red"), fontweight="bold")

plt.title("Revenue Concentration: Share of Revenue by Largest Orders")
plt.xlabel("Cumulative % of Orders (largest to smallest)")
plt.ylabel("Cumulative % of Total Revenue")
plt.xlim(0, 100)
plt.ylim(0, 105)
plt.grid(alpha=0.3)
plt.legend(loc="lower right")
plt.tight_layout()
plt.savefig("charts/q4_custom.png", dpi=150)
plt.show()