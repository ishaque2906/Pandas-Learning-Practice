import pandas as pd
import numpy as np
data ={
  "Name":["ishak",np.nan,"kaif","ahmad","saif","fardeen",np.nan],
  "Age":[22,20,21,23,np.nan,18,25],
  "Department":["IT","HR",np.nan,"Security","CyberSecurity",np.nan,"helper"],
  "Salary":[900000,np.nan,40000,45000,np.nan,50000,600000]
}
df = pd.DataFrame(data)
print(df)
print(df.notnull())
print(df.dropna())
print(df.dropna(axis=1))
