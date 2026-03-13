#pip install pandas scipy statsmodels
import pandas as pd
import scipy.stats as stats
from statsmodels.stats.multicomp import pairwise_tukeyhsd

group1 = [10,20,30,40]
group2 = [11,22,33,44]
group3 = [20,40,60,80]
group4 = [22,44,66,88]

# Combine data correctly
data = pd.DataFrame({
    'value': group1 + group2 + group3 + group4,
    'group': (['Group1'] * len(group1) +
              ['Group2'] * len(group2) +
              ['Group3'] * len(group3) +
              ['Group4'] * len(group4))
})

# Perform one-way ANOVA
f_statistics, p_value = stats.f_oneway(group1, group2, group3, group4)

print("One-way ANOVA")
print("F-statistic:", f_statistics)
print("P-value:", p_value)

# Tukey-Kramer Post Hoc Test
tukey_result = pairwise_tukeyhsd(data['value'], data['group'])
print("\n tukey kramer post hoc test :")

print(tukey_result)
