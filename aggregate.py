import pandas as pd

"--- Exercise 1 ---"
df = pd.read_csv("data/clean_sales.csv")

print(df.groupby("region")["revenue"].sum().reset_index())

df["month"] = df["order_date"].dt.month

print(df.info())
