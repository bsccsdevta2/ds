#pip install pandas matplotlib scikit-learn
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.preprocessing import MinMaxScaler , StandardScaler
df = pd.read_csv('wine.csv' , header=None , usecols=[0,1,2] , skiprows=1)
df.columns=['classlabel', 'Alcohol', 'Malik Acid']
print("original DataFrame :")
print(df)
scaling = MinMaxScaler()
scaled_value= scaling.fit_transform(df[['Alcohol','Malik Acid']])
df[['Alcohol','Malik Acid']]=scaled_value
print("\n Dataframe after MInMax Scaling")
print(df)
scaling_std = StandardScaler()
scaled_std_value= scaling.fit_transform(df[['Alcohol','Malik Acid']])
df[['Alcohol','Malik Acid']]=scaled_std_value
print("\n Dataframe after Standard Scaling")
print(df)
