# concat(),merge(),join()

import pandas as pd

employees = pd.DataFrame({
    "ID": [1, 2, 3, 4],
    "Name": ["Kaif", "Ishak", "Ahmad", "Saif"],
    "Department": ["IT", "HR", "IT", "Security"]
})

salary = pd.DataFrame({
    "ID": [1, 2, 3, 5],
    "Salary": [40000, 30000, 50000, 25000]
})

print(pd.concat([employees,salary],ignore_index=True))
print(pd.concat([employees,salary],axis=1))
print(pd.merge(employees,salary,on="ID"))
print(pd.merge(employees,salary,how="inner"))

print("-------------------------------------------")

print(pd.merge(employees,salary,how="left"))
print(pd.merge(employees,salary,how="right"))
print(pd.merge(employees,salary,how="outer"))

print("-------------------------------------------")


employee = pd.DataFrame ({
  "ID":[1,2,3,4],
  "Name":["kaif","ishak","ahmad","wasim"],
  "Department":["HR","IT","security","IT"]
})

salarys = pd.DataFrame({
  "ID":[1,2,3,5],
  "Salary":[40000,60000,30000,25000],
  "Bonus":[2000,5000,1000,1200]
})

result = pd.merge(employee,salarys,on="ID")
print(result)
print(pd.merge(employee,salarys,how="outer"))

result = pd.merge(employee, salarys, on="ID", how="outer")

result = result.fillna(0)

result["Total_pay"] = result["Salary"] + result["Bonus"]
print(result)

print(result.loc[result["Total_pay"].idxmax()])