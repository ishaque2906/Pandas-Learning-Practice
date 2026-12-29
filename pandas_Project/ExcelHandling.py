import pandas as pd

df = pd.read_csv(r"C:\Pandas\pandas_Project\employees.csv")
df.to_excel(r"C:\Pandas\pandas_Project\employees.xlsx", index=False)
df.to_excel(r"C:\Pandas\pandas_Project\employees.xlsx", index=False, sheet_name='Employees')
df = pd.read_excel(r"C:\Pandas\pandas_Project\employees.xlsx", sheet_name='Employees')
excel = pd.ExcelFile(r"C:\Pandas\pandas_Project\employees.xlsx")
high_salary = df[df["Salary"] > 30000]
with pd.ExcelWriter("company.xlsx") as writer:

    df.to_excel(writer, sheet_name="All Employees", index=False)

    high_salary.to_excel(writer, sheet_name="High Salary", index=False)
excel = pd.ExcelFile("company.xlsx")

print(excel.sheet_names)    

print(df)