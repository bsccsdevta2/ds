#pip install pandas numpy matplotlib seaborn scipy
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sb
import warnings
from scipy import stats

warnings.filterwarnings("ignore")

# Load dataset
df = sb.load_dataset('mpg')

print(df)

# Describe columns
print(df['horsepower'].describe())
print(df['model_year'].describe())

# Create horsepower category
bins = [0,75,150,240]
df['horsepower_new'] = pd.cut(df['horsepower'], bins=bins, labels=['l','m','h'])

c = df['horsepower_new']
print(c)

# Create model year category
ybins = [69,72,74,84]
label = ['t1','t2','t3']

df['modelyear_new'] = pd.cut(df['model_year'], bins=ybins, labels=label)

newyear = df['modelyear_new']
print(newyear)

# Create contingency table
df_chi = pd.crosstab(df['horsepower_new'], df['modelyear_new'])

print(df_chi)

# Chi-square test
print(stats.chi2_contingency(df_chi))
