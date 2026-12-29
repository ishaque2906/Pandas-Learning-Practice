# Memory and Optimization in pandas

import pandas as pd

data = {
    "Name": ["Amit", "Rahul", "Sara", "John"],
    "Department": ["IT", "HR", "IT", "Sales"],
    "Age": [25, 28, 24, 30],
    "Salary": [40000, 30000, 50000, 35000]
}

df = pd.DataFrame(data)

print(df.memory_usage(deep=True)) # this check how much memory each columns consume
print(df.memory_usage(deep=True).sum()) # this check how much memory total consume
print(df.dtypes) # use for check data type

print("--------------------------------------------------")

before = df.memory_usage(deep=True).sum() # this check how much memory total consume before optimization
print("Memory before:", before, "bytes")

df["Age"] = df["Age"].astype("Int8") # this is change the data type
df["Department"] = df["Department"].astype("category") # this is change the data type
print(df.dtypes)

after = df.memory_usage(deep = True).sum() # this check how much memory total consume after optimization
print("Memory after:", after, "bytes")

saved = before - after
print("Memory saved:", saved, "bytes") # check how much memory saved after optimization

reduction = (saved / before) * 100
print("Memory reduction:", reduction, "%") # check how much memory reduced after optimization




