import pandas as pd

employee = pd.DataFrame({
  "ID":[1,2,3],
  "Name":["Ishak","Qasim","Adil"],
  "Salary":[10000000,30000,400000]

})

salary = pd.DataFrame({
  "ID":[1,2,3],
  "Name":["wasim","sahil","Adil"],
  "Salary":[1000000,30000,400000]
})

result = pd.merge(employee,salary,on="ID",how="outer") # how="inner" for inner join, how="outer" for outer join, how="left" for left join, how="right" for right join
print(result)
