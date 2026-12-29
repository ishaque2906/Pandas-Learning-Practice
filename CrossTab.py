import pandas as pd

data = {
    "Name": ["Amit", "Rahul", "Sara", "John", "Priya", "Ali"],
    "Department": ["IT", "HR", "IT", "HR", "Sales", "Sales"],
    "Gender": ["Male", "Male", "Female", "Male", "Female", "Male"],
    "Salary": [40000, 30000, 50000, 35000, 45000, 38000]
}

df = pd.DataFrame(data)

# Creating a crosstab to analyze the count of employees by Department and Gender
result = pd.crosstab(
  
  df["Department"],
  df["Gender"],
  normalize="all", # normalize the counts to get the percentage of employees in each department and gender
  margins=True,
)
print(result * 100) # multiply the result by 100 to get the percentage of employees in each department and gender

print("------------------------------")

result = pd.crosstab(
    index=df["Department"],
    columns=df["Gender"],
    values=df["Salary"],
    aggfunc="mean"
)
print(result)
