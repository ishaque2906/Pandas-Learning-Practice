import pandas as pd
import numpy as np
data = {
    "Name": ["Ali", "Ahmed", "Sara", "John", "Zoya"],
    "Age": [22, np.nan, 24, 21, np.nan],
    "Salary": [30000, 40000, np.nan, 35000, 50000],
    "Department": ["IT", "HR", np.nan, "Finance", "IT"]
}

df = pd.DataFrame(data)

print(df)
print(df.isnull())
print(df.isnull().sum())
print(df.notnull())
print(df.notnull().sum())
print(df.dropna())

print(df.fillna(0))

