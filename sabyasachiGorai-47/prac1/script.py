import pandas as pd # handels excel/csv 
import numpy as np # for calculations
from scipy.stats import gmean,mode

# Step 1: Load the Excel file
# data extracted from page 101 table 3 from the given research paper
df = pd.read_excel("literacy_data.xlsx")
print(df)
# Step 2: Creating a function to calculate statistics
def get_stats(data):
    return {
        "Arithmetic Mean": np.mean(data),
        "Geometric Mean": gmean(data),
        "Median": np.median(data),
        "Standard Deviation": np.std(data, ddof=1),
        "Mode": mode(data).mode[0]
    }

# Step 3: Appling this to each category (column)
report = {}
for col in df.columns[1:]:  # skip 'Year'
    report[col] = get_stats(df[col].to_list())

# Step 4: Converting to DataFrame for clean export
report_df = pd.DataFrame(report).T # transpose to make rows = categories
report_df = report_df.round(2)

# Step 5: Saving to new Excel file
report_df.to_excel("literacy_report.xlsx")

print("Report generated and saved as literacy_report.xlsx")
print(report)
