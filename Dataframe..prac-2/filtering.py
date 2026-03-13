import pandas as pd
import numpy as np
data = pd.read_csv('iris.csv')
#print(data)
opt1= data.loc[(data['sepal_width']==3) & (data['sepal_length']<5)]
print(opt1)
