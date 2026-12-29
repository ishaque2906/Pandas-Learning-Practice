import pandas as pd

data = {
    "Name": ["Kaif", "Ishak", "Ishak","Ahmad", "Saif", "Iqra"],
    "Age": [21, 22,22, 23, 19, 20],
    "Salary": [40000, 900000,900000, 45000, 25000, 30000]
}

df = pd.DataFrame(data)
print(df.sort_values(by="Salary"))
print(df.sort_values(by="Salary",ascending= True)) # print value in ascending orders small-to-large 
print(df.sort_values(by="Salary",ascending= False))# print value in descending orders large-to-small
print(df.sort_values(by=["Age","Salary"]))
print("---------------------")
# Sort Index
print(df.sort_index(ascending=False))
print("---------------------")
# Removing Duplicates values
print(df.duplicated()) # identifies duplicates values 
print(df.drop_duplicates())# removes duplicates rows from DataFrame 
print(df.drop_duplicates(subset="Name")) # removes duplicates columns from DataFrame
print(df.drop_duplicates(keep="last")) # KEEP the last occurrence value



