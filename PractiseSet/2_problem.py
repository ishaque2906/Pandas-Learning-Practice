import pandas as pd

data={
  "Name":["ali","ahmad","sara","john"],
  "Python":[85,90,95,70],
  "Maths":[78,88,92,75],
  "Science":[90,85,96,80]
}

df = pd.DataFrame(data)
print(df)
print(df.columns)
print(df.dtypes)
print(df.size)
print(df.mean(axis=0, numeric_only=True))
