import pandas as pd
from scipy.stats import kruskal

# Load the Excel file
df = pd.read_excel("Table5_NonLiteracy.xlsx")

# Group data by year (each year is a separate group)
groups = [group['Non_Literate'].values for name, group in df.groupby('Year')]

# Perform Kruskal-Wallis Test
stat, p_value = kruskal(*groups)

print("Kruskal-Wallis H statistic:", stat)
print("p-value:", p_value)

# Interpretation
alpha = 0.05
if p_value < alpha:
    print("Reject H0 → Significant impact of time on non-literacy.")
else:
    print("Fail to reject H0 → No significant impact of time on non-literacy.")
