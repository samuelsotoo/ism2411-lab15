import pandas as pd

df = pd.read_csv("data/clean_sales.csv")

print(df.groupby("region")["revenue"].sum().reset_index())
