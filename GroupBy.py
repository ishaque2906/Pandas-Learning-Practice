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
print(df.groupby("Department")["Salary"].min())
print(df.groupby("Department")["Salary"].size())
# Advanced Groupby
print(df.groupby(["Department","Age"])["Salary"].mean())
print(df.groupby(["Department","Name"])["Age"].mean())



# agg() - multiple calculation toghether
print(
  df.groupby("Department")["Salary"].agg(
    ["mean","max","min","sum","count"]
  )
)

# Multiple aggregation on multiple columns

result = df.groupby("Department").agg({
    "Salary": ["mean", "max", "min"],
    "Age": ["mean", "max"]
})

print(result)

# Groupby with filter()
result = df.groupby("Department").filter(
    lambda x: len(x) > 2
)

print(result)