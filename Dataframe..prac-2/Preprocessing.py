import pandas as pd
df = pd.read_csv("titanic.csv")
#df.head(10)
#print(df)

#replacing...fillna
df1= df.fillna(value=0)
print(df1)

#dropping...dropna
df.dropna(inplace=True)
print(df)

#
