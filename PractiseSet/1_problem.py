import pandas as pd

numbers = pd.Series([2,4,6,8,10])
student = pd.Series(["ishak","kaif","sahil","wasim","ameal"])

data={
  "Name": ["hamza","yaqub","arif","arhan"],
  "Age" : [3,16,10,8],
  "Marks" : [56,97,89,100]
}
datas = pd.DataFrame(data)
print(datas)
print(datas.shape)
print(datas.size)
print(datas.ndim)
print(datas.dtypes)