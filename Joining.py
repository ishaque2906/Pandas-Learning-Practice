import pandas as pd

employee = pd.DataFrame({
  "Name":["ishak","kaif","ahmad"]
},index=[1,2,3])

salary = pd.DataFrame({
  "Salary":[10000,8000,7000]
},index=[1,2,3])
print(employee.join(salary))