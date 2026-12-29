import pandas as pd

data = {
    "Name": ["Amit", "Rahul", "Sara", "John"],
    "Department": ["IT", "HR", "IT", "Sales"],
    "Age": [25, 28, 24, 30],
    "Salary": [40000, 30000, 50000, 35000]
}

df = pd.DataFrame(data)

print(df.memory_usage(deep=True)) # this check how much memory each columns consume  
print(df.dtypes)  # use for check data type 
df["Salary"] = df["Salary"].astype("Float64") # this is change the data type 

numeric_df = df.select_dtypes(include="number")
print(numeric_df)

