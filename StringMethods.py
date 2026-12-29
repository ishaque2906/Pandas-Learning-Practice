import pandas as pd
data = {
    "Name": [" kaif ", "ISHAK", "ahmad", "SAIF ", " zaid"],
    "Email": [
        "kaif@gmail.com",
        "ishak@yahoo.com",
        "ahmad@gmail.com",
        "saif@outlook.com",
        "zaid@gmail.com"
    ],
    "Department": ["IT", "HR", "IT", "Security", "HR"]
}

df = pd.DataFrame(data)

df["Name"] = df["Name"].str.strip()
df["Name"] = df["Name"].str.lower()
df["Email"] = df["Email"].str.lower()
df["Name_len"] = df["Name"].str.len()
print(df)
print(df["Name_len"])

print("-----------------------------------------------")

print(df[df["Email"].str.contains("gmail", case=False)])
print(df[df["Name"].str.contains("s", case=False)])
df["Email_domain"]= df["Email"].str.split("@").str[-1]
print(df[df["Department"] == "IT"])
print(df)