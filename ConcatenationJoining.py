import pandas as pd 

data1 = pd.DataFrame({
  "Name":["ishak","jaid"],
  "Age":[22,21]
})

data2 = pd.DataFrame({
  "Name":["Saif","Kaif"],
  "Age":[19,20]
})
print(pd.concat([data1,data2], axis=1))

