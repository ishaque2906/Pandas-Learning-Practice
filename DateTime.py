import pandas as pd

data = {
    "Name": ["Kaif", "Ishak", "Ahmad", "Saif"],
    "Joining_Date": ["2024-01-15", "2023-05-20", "2022-11-10", "2025-03-25"]
}

df = pd.DataFrame(data)
#convert data into dates
df["Joining_Date"] = pd.to_datetime(df["Joining_Date"])
#extract year month and day
df["Year"] = df["Joining_Date"].dt.year
df["Month"] = df["Joining_Date"].dt.month
df["day"] = df["Joining_Date"].dt.day
# extract day of the week
df["Day_name"] = df["Joining_Date"].dt.day_name()
# Filter records using dates 
print("---------------------------------")
print(df[df["Joining_Date"] > "2023-01-01"])
print(df[df["Joining_Date"].between("2023-01-01", "2024-12-31")])
# calculate date differences
today = pd.Timestamp.today()
df["Day_worked"] = (today-df["Joining_Date"]).dt.days

print(df)
print(df.dtypes)