# 4. Refer table 4: is there any significant impact of gender on the education level? Test it on 95% confidence using Chi-square test.
import pandas as pd
from scipy.stats import chi2_contingency

# Load the prepared Table 4 Excel file
df = pd.read_excel("table4_education_gender.xlsx")

# We only need overall Male vs Female distribution, so we aggregate
# Sum across all periods for each gender separately
gender_groups = {
    "Male": df[df["Group"].str.contains("Males")][["Not Literate", "Primary", "Middle", "Secondary+"]].sum(),
    "Female": df[df["Group"].str.contains("Females")][["Not Literate", "Primary", "Middle", "Secondary+"]].sum()
}

# Convert to DataFrame (rows = male/female, columns = education levels)
contingency_table = pd.DataFrame(gender_groups).T
print("Contingency Table:\n")
print(contingency_table)

# Perform Chi-Square Test
chi2, p, dof, expected = chi2_contingency(contingency_table)

print("\nChi-Square Test Result:")
print(f"Chi-square value: {chi2:.3f}")
print(f"p-value: {p:.5f}")
print(f"Degrees of freedom: {dof}")
print("\nExpected frequencies:")
print(expected)

# Decision at 95% confidence
alpha = 0.05
if p < alpha:
    print("\nConclusion: REJECT the null hypothesis.")
    print("There IS a significant impact of gender on education level.")
else:
    print("\nConclusion: FAIL TO REJECT the null hypothesis.")
    print("There is NO significant impact of gender on education level.")
