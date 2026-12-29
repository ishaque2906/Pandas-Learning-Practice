# map() method
import pandas as pd
data = {
  "Name":["ishak","ahmad","hamza"],
  "Age":[22,21,9]
}

df = pd.DataFrame(data)

df["Name"] = df["Name"].map({
  "ishak" : "ishaq",
  "ahmad" : "kaif",
  "hamza" : "arhan"
})
print(df)

print("--------------------------------------------")

# apply() method
marks = pd.Series([35,45,55,65,75])
print(marks.apply(lambda x : x + 5))

print("--------------------------------------------")

data = {
  "Name":["ishak","ahmad","hamza"],
  "Department":["IT","HR","unknown"]
}
df = pd.DataFrame(data)

df["Department"] = df["Department"].replace("unknown","study")

print(df)