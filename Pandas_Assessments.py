import pandas as pd

data = {
    "Employee_ID": [101, 102, 103, 104, 105, 106, 107, 108, 109, 110],
    "Name": ["Amit", "Rahul", "Sara", "John", "Priya", "Ali", "Neha", "Sam", "Riya", "David"],
    "Department": ["IT", "HR", "IT", "HR", "Sales", "Sales", "IT", "HR", "Sales", "IT"],
    "Gender": ["Male", "Male", "Female", "Male", "Female", "Male", "Female", "Male", "Female", "Male"],
    "Age": [25, 28, 24, 30, 27, 26, 23, 29, 25, 31],
    "Salary": [40000, 30000, 50000, 35000, 45000, 38000, 55000, 32000, 48000, 60000],
    "Experience": [2, 4, 1, 5, 3, 2, 1, 6, 3, 7],
    "Joining_Date": ["2023-01-15", "2022-05-10", "2024-02-20", "2021-08-12", "2023-06-18", "2022-11-25", "2024-01-05", "2020-04-15", "2023-09-10", "2019-12-01"]
}

df = pd.DataFrame(data)


print(df.iloc[0:5]) # Display the first 5 rows of the DataFrame
print(f"Numbers of rows:{df.shape[0]}, Numbers of columns:{df.shape[1]}")  # Display the number of rows and columns.
# Display column names and data types.
for col in df.columns:
    print(f"{col}: {df[col].dtype}")

df["Joining_Date"] = pd.to_datetime(df["Joining_Date"]) # Convert Joining_Date into datetime format.   
print(f"Average Salary: {df['Salary'].mean()}") # Display the Average Salary.

print(df[df["Salary"] > 40000])

print(df[(df["Department"] == "IT") & (df["Experience"] > 2)])

df.sort_values(by="Salary", ascending=False) #Sort employees by salary in descending order.
print (df[df["Salary"] == df["Salary"].max()]) # Display the maximum salary in the dataset.
print(df)