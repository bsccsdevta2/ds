import pandas as pd
import numpy as np
data = pd.read_csv('iris.csv')
#print(data)
#print(data['sepal_length'])
#print(data['sepal_length']*2)
print(data['sepal_length']==2)

groups = data.groupby('species')
a = groups.get_group('setosa')
print(a)
