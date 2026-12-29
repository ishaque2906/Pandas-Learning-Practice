# DateTime Practise 
import pandas as pd

data = {
    "Name": ["Ishak", "Ahmad", "Saif" , "Adil" , "Zaid"],
    "Joining_Date": [
        "2022-05-15",
        "2023-08-20",
        "2024-01-10",
        "2021-12-05",
        "2025-03-25"
    ],
    "Salary": [40000, 30000, 50000, 25000, 35000]
}

df = pd.DataFrame(data)

df["Joining_Date"] = pd.to_datetime(df["Joining_Date"])
df["Year"] = df["Joining_Date"].dt.year
df["Month"] = df["Joining_Date"].dt.month
df["Day_name"] = df["Joining_Date"].dt.day_name()

print(df[df["Joining_Date"] > "2023-01-01"])
print(df[df["Joining_Date"].between("2022-01-01","2024-01-01")])
print(df["Joining_Date"].min() )
today = pd.Timestamp.today()
df["Day_worked"] = (today - df["Joining_Date"]).dt.days
print(df)
