import pandas as pd
import numpy as np
from scipy.stats import gmean
d = pd.read_excel("literacy_data.xlsx")
# print(d.head())
# print(d.columns)

def get_status(data):
    return{
        "Arithmetic Mean": np.mean(data),
        "Geometric Mean": gmean(data),
        "Median": np.median(data),
        "Standard Deviation": np.std(data, ddof=1)
    }


report = {}
for col in d.columns[1:]:
    report[col] = get_status(d[col])
    # print(type(d[col]))

print(report)
report_df = pd.DataFrame(report)
print(report_df)