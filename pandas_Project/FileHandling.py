import pandas as pd

# Reading the CSV Files
df = pd.read_csv(r"C:\python\Pandas\pandas_Project\employees.csv")
df = pd.read_csv(r"C:\python\Pandas\pandas_Project\employees.csv",nrows=3)
df = pd.read_csv(r"C:\python\Pandas\pandas_Project\employees.csv",nrows=2)
df = pd.read_csv(r"C:\python\Pandas\pandas_Project\employees.csv",usecols=["Name","Salary"])
print("------------------------------------------------------")
df = pd.read_csv(r"C:\python\Pandas\pandas_Project\employees.csv", nrows=4)
df = pd.read_csv(r"C:\python\Pandas\pandas_Project\employees.csv", usecols=["Name","Department","Age"])
df = pd.read_csv(r"C:\python\Pandas\pandas_Project\employees.csv", skiprows=[1,2])
df = pd.read_csv(r"C:\python\Pandas\pandas_Project\employees.csv")
df = pd.read_csv(r"C:\python\Pandas\pandas_Project\employees.csv")

# Writing the CSV Files 
df.to_csv("new_employees.csv", index=False)
df.to_csv("selected_employees.csv")
df.to_csv("employees_no_index.csv")
df.to_csv("employees_with_index.csv", index=False)
high_salary = df[df["Salary"]>30000]
high_salary.to_csv("high_salary.csv",index=False)
medium_salary = df[df["Salary"].between(30000,45000)]
medium_salary.to_csv("medium_salary.csv", index = False)

print(df.tail(3))
df.info()
print(df.head())
print(high_salary)
print(medium_salary)