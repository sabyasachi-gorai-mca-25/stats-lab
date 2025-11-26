import pandas as pd
import matplotlib.pyplot as plt

# Load data
data_1983 = pd.read_excel("primary_sector_1983.xlsx")
data_1993 = pd.read_excel("primary_sector_1993_94.xlsx")

values_1983 = data_1983["Middle Level Education % (1983)"].tolist()
values_1993 = data_1993["Middle Level Education % (1993-94)"].tolist()

# ----- Boxplot for 1983 -----
plt.figure(figsize=(7, 7))
plt.boxplot(values_1983)
plt.title("Boxplot of Middle-Level Education (Primary Sector) – 1983")
plt.ylabel("Percentage")
plt.show()

# ----- Boxplot for 1993–94 -----
plt.figure(figsize=(7, 7))
plt.boxplot(values_1993)
plt.title("Boxplot of Middle-Level Education (Primary Sector) – 1993–94")
plt.ylabel("Percentage")
plt.show()
