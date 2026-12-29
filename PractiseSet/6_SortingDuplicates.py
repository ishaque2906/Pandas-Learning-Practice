import pandas as pd

data = {
    "Name": ["Kaif", "Ishak", "Ahmad", "Saif", "Kaif", "Iqra", "Ishak"],
    "Age": [21, 22, 23, 19, 21, 20, 22],
    "Department": ["IT", "HR", "IT", "Security", "IT", "HR", "HR"],
    "Salary": [40000, 90000, 45000, 25000, 40000, 30000, 90000]
}

df = pd.DataFrame(data)
print(df)

print(df.sort_values("Age"))
print(df.sort_values("Salary",ascending=False))
print(df.sort_values("Name"))
print(df.sort_index())
print("--------------------------")
print(df.duplicated())
print(df.drop_duplicates())
print(df.drop_duplicates(keep="last"))
print("--------------------------")
print(df.sort_values(by=["Department","Salary"]))
print(df.drop_duplicates(subset="Name"))

print(df.sort_values(by="Salary",ascending=False))
print(df.sort_values(by="Salary"))
