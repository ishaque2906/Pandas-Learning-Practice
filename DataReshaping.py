import pandas as pd

data = {
    "Name": ["Amit", "Rahul", "Sara"],
    "Math": [85, 90, 95],
    "Science": [80, 88, 92],
    "English": [78, 85, 89]
}

df = pd.DataFrame(data)
df["Class"] = ["A","B","A"]

# melt() Function
result = pd.melt(
  df,
  id_vars=["Name"],
  var_name="Subject",
  value_name="Marks"
)
print(result)
print('------------------------------------------------------------------')
result = pd.melt(
  df,
  id_vars =["Name"],
  value_vars =["Science","Math"],
  var_name = "Subject",
  value_name = "Marks"
)
print(result)
print('------------------------------------------------------------------')
result = pd.melt(
  df,
  id_vars = ["Name","Class"],
  var_name = "Subject",
  value_name = "Marks"
)
print(result)

print('------------------------------------------------------------------')
# pivot() Function

data1 = {
    "Name": ["Amit", "Amit", "Rahul", "Rahul", "Sara", "Sara","Amit"],
    "Subject": ["Math", "Science", "Math", "Science", "Math", "Science","Math"],
    "Marks": [85, 80, 90, 88, 95, 92,95]
}

df1 = pd.DataFrame(data1)

result1 = df1.pivot_table(
  index = ["Name"],
  columns = "Subject",
  values = "Marks",
  aggfunc = "mean"
)
print(result1)  

print("---------------------------------------------------------")
# Stack() Function

data2 = {
    "Name": ["Amit", "Rahul", "Sara"],
    "Math": [85, 90, 95],
    "Science": [80, 88, 92]
}

df2 = pd.DataFrame(data2)

df2 = df.set_index("Name")
results = df2.stack()
print(results)
# reset_index() convert it into a regular DataFrame
result = df.stack().reset_index()
result.columns = ["Name", "Subject", "Marks"]
print(result)

data3 = {
    "Name": ["Amit", "Rahul", "Sara"],
    "Math": [85, 90, 95],
    "Science": [80, 88, 92]
}

df3 = pd.DataFrame(data3)

df3 = df3.set_index("Name")
stacked = df3.stack()
print(stacked)

average = stacked.groupby(level=1).mean()
print(average)
