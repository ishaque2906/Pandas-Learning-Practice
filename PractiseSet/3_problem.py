import pandas as pd

employee ={
  "Employee ID":[1,2,3,4,5],
  "Employee Name":["ishak","saif","kaif","noman","kadir"],
  "Department":["IT","python","frontend","MySQL","security"],
  "Salary":[50000,33000,24000,15000,10000],
  "Experience":["3 years","2 years","1 year","5 months","4 years"]
}
df = pd.DataFrame(employee)
print(df)
print(df["Salary"].mean())
print(df["Salary"].max())
print(df["Salary"].min())
print(df.shape)
print(df.ndim)