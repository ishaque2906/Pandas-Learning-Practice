import pandas as pd

data = {
    "Name": ["Kaif", "Ishak", "Ahmad", "Sara", "Saif", "Zaid"],
    "Department": ["IT", "HR", "IT", "HR", "IT", "HR"],
    "Salary": [40000, 30000, 50000, 35000, 45000, 25000],
    "Age": [21, 22, 23, 20, 24, 25]
}

df = pd.DataFrame(data)

print(df)

df.groupby("Department")

print(df.groupby("Department")["Salary"].mean())
print(df.groupby("Department")["Salary"].sum())
print(df.groupby("Department")["Salary"].max())
print(df.groupby("Department").count())
print("------------------------------------------------")

print(df.groupby("Department")["Salary"].min())
print(df.groupby("Department")["Age"].mean())
print(df.groupby(["Department","Age"]))
print(df.groupby("Department")["Salary"].agg(
  ["mean","max","min"]
))
print("------------------------------------------------")
print(df.groupby("Department")["Salary"].mean())
print(df.idxmax())