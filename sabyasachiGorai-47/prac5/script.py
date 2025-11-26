import pandas as pd
from scipy.stats import mannwhitneyu

# Load Excel file
df = pd.read_excel("Table5_NonLiteracy.xlsx")

# Split data into early vs later periods
early = df[df["Year"] <= 1993]["Non_Literate"]
late = df[df["Year"] >= 1999]["Non_Literate"]

# Perform Mann-Whitney U Test
stat, p_value = mannwhitneyu(early, late, alternative='two-sided')

print("Early years:", list(early))
print("Later years:", list(late))
print("U Statistic =", stat)
print("p-value =", p_value)

# Interpretation
alpha = 0.05
print("\nConclusion:")
if p_value < alpha:
    print("Significant impact of time on non-literacy at 5% level.")
    print("Non-literacy rates changed significantly from 1983 to 2009.")
else:
    print("No significant impact of time on non-literacy at 5% level.")
