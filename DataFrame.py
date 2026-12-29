# DataFrame ()
import pandas as pd

data = {
  "Name" : ["ishaq","ahmad","sahil"],
  "Age" : [21,20,19],
  "Marks" : [87,66,90]
}

df = pd.DataFrame(data)
print(df)