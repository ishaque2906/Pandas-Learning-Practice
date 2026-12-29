import pandas as pd
data ={
  "Name":["ishak","iqra","kaif","ahmad","saif","fardeen","zaid"],
  "Age":[22,20,21,23,19,18,25],
  "Department":["IT","HR","Backend","Security","CyberSecurity","Member","helper"],
  "Salary":[900000,30000,40000,45000,25000,50000,600000]
}
df = pd.DataFrame(data)
print(df)

print(df[df["Salary"]>30000])
print(df[df["Age"]<22])
print(df[df["Department"]=="HR"])
print(df[df["Salary"]==25000])

print(df[(df["Age"] > 20) & (df["Salary"] < 40000)])
print(df[(df["Department"]=="HR") | (df["Salary"]>40000)])
print(df[df["Department"]=="IT"])

print(df[df["Salary"].between(25000,45000)])
print(df[df["Department"]!="HR"])
print(df[(df["Age"]>20) & (df["Department"]=="IT")])