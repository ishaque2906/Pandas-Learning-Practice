# Conditional Filtering
import pandas as pd
data ={
  "Name":["ishak","iqra","kaif","ahmad","saif","fardeen","zaid"],
  "Department":["IT","HR","Backend","Security","CyberSecurity","Member","helper"],
  "Salary":[900000,30000,40000,45000,20000,50000,600000]
}
df = pd.DataFrame(data)
print(df)

# using conditional operators in pandas
print(df[df["Salary"]>30000])
print(df[df["Salary"]<40000])
print(df[df["Department"]=="IT"])
print(df[df["Salary"]!=30000])
print("-------------------------------------------------------")
print(df[(df["Department"]=="HR") & (df["Salary"]>30000)])
print(df[(df["Department"]=="IT") | (df["Salary"]>900000)])
print("-------------------------------------------------------")
print(df[df["Department"].isin(["IT","HR"])])
print(df[df["Salary"].between(20000,40000)])