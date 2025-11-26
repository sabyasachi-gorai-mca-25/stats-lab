import pandas as pd
from scipy.stats import spearmanr

# Load the Excel file
df = pd.read_excel("spearman_1994_2000.xlsx")

# Extract values for the two years
data_1994 = df["Data_1994"]
data_2000 = df["Data_2000"]

# Spearman Rank Correlation
corr, p_value = spearmanr(data_1994, data_2000)

print("Spearman Rank Correlation:", corr)
print("P-value:", p_value)

# Interpretation
if corr > 0.7:
    print("Strong positive correlation")
elif corr > 0.4:
    print("Moderate positive correlation")
else:
    print("Weak correlation")
