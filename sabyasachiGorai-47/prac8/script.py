import pandas as pd
from scipy.stats import f_oneway

# Load Excel file
df = pd.read_excel("anova_sector_treatment.xlsx")

# Extract the 3 treatment groups
primary = df["Primary"]
secondary = df["Secondary"]
tertiary = df["Tertiary"]

# Perform One-Way ANOVA
f_stat, p_value = f_oneway(primary, secondary, tertiary)

print("F-statistic:", f_stat)
print("p-value:", p_value)

alpha = 0.05
if p_value < alpha:
    print("Conclusion: Significant impact of sector (treatment factor).")
else:
    print("Conclusion: No significant impact of sector (treatment factor).")
