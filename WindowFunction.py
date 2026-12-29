import pandas as pd

data = {
    "Date": [
        "2026-01-01",
        "2026-01-02",
        "2026-01-03",
        "2026-01-04",
        "2026-01-05",
        "2026-01-06"
    ],
    "Sales": [1000, 1500, 1200, 1800, 2000, 1600]
}

df = pd.DataFrame(data)

df["Date"] = pd.to_datetime(df["Date"])

df["Rolling_Avg"] = df["Sales"].rolling(window=3).mean() # The window moves forward by one row and calculates again.
df["Cumulative_Avg"] = df["Sales"].expanding().mean() # Unlike rolling windows, the number of observations keeps increasing.
df["Total_Sales"] = df["Sales"].cumsum() # calculate the total sales 
df["Maximum_Sales"] = df["Sales"].cummax()
df["Minimum_Sales"] = df["Sales"].cummin() 
df["Previous_Days_Sales"] = df["Sales"].shift()
df["Sales_Difference"] = (
    df["Sales"] - df["Previous_Days_Sales"]
)

print(df)

