import pandas as pd

data = {
    "Name": ["Amit", "Rahul", "Sara", "John", "Priya", "Ali"],
    "Department": ["IT", "HR", "IT", "HR", "Sales", "Sales"],
    "Gender": ["Male", "Male", "Female", "Male", "Female", "Male"],
    "Salary": [40000, 30000, 50000, 35000, 45000, 38000]
}

df = pd.DataFrame(data)

print(df)
print("--------------------------------")
pivot = df.pivot_table(
  values = "Salary",
  index = "Department",
  columns = "Gender",
  aggfunc = "mean"  # aggregate function to calculate the mean salary for each department
)
print(pivot)

print("--------------------------------")

pivot = df.pivot_table(
  values = "Salary",
  index = "Department",
  aggfunc = ["max","sum"]  # aggregate function to calculate the max and sum salary for each department
)
print(pivot)

print("--------------------------------")

pivot = df.pivot_table(
  values = "Salary",
  index = "Department",
  columns = "Gender",
  aggfunc = ["mean","sum"]
)
pivot = pivot.fillna(0) # replace NaN values with 0
print(pivot)

print("--------------------------------")

pivot = df.pivot_table(
  values = "Salary",
  index = "Department",
  columns = "Gender",
  aggfunc = ["mean"],
  margins = True, # add a row and column for the total
  
)
print(pivot)

