#pip install numpy
#pip install scipy
#pip install matplotlib
#pip install numpy scipy matplotlib
import numpy as np
import matplotlib.pyplot as plt
from scipy import stats

# Input sample data
np.random.seed(42)

sample1 = np.random.normal(loc=10, scale=2, size=30)
sample2 = np.random.normal(loc=12, scale=2, size=30)

# t-test
t_statistic, p_value = stats.ttest_ind(sample1, sample2)

alpha = 0.05

print("Result of two-sample t-test:")
print("t-statistic:", t_statistic)
print("Degrees of Freedom:", len(sample1) + len(sample2) - 2)

# Plot histogram
plt.hist(sample1, alpha=0.5, label="Sample 1")
plt.hist(sample2, alpha=0.5, label="Sample 2")

# Mean lines
plt.axvline(np.mean(sample1), color='blue', linestyle='dashed', linewidth=2)
plt.axvline(np.mean(sample2), color='orange', linestyle='dashed', linewidth=2)

plt.title("Distribution of Sample 1 and Sample 2")
plt.xlabel("Values")
plt.ylabel("Frequency")
plt.legend()

# Critical region
critical_region = np.linspace(min(sample1.min(), sample2.min()),
                              max(sample1.max(), sample2.max()),
                              1000)

plt.fill_between(critical_region, 0, 5, color='red', alpha=0.3,
                 label="Critical Region")

plt.text(11.5, 4, f"T-statistic: {t_statistic:.2f}",
         color='black', backgroundcolor='white')

plt.show()

# Decision
if p_value < alpha:
    print("Conclusion: There is significant evidence to reject the null hypothesis.")
    print("Interpretation: The mean of sample 1 is significantly higher than that of sample 2.")
else:
    print("Conclusion: Fail to reject the null hypothesis.")
    print("Interpretation: There is not enough evidence to claim a significant difference between the means.")
