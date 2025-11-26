import pandas as pd
import matplotlib.pyplot as plt

# Load the data from Excel files
data_1983 = pd.read_excel("primary_sector_1983.xlsx")
data_1993 = pd.read_excel("primary_sector_1993_94.xlsx")

# Extract the numeric values
values_1983 = data_1983["Middle Level Education % (1983)"].tolist()
values_1993 = data_1993["Middle Level Education % (1993-94)"].tolist()

# Create boxplots
plt.figure(figsize=(8, 6))
plt.boxplot([values_1983, values_1993], tick_labels=["1983", "1993-94"])

# Titles and labels
plt.title("Boxplot of Middle-Level Education in Primary Sector (1983 vs 1993-94)")
plt.ylabel("Percentage of Workers (Middle Level Education)")
plt.xlabel("Year")

plt.yticks(range(0, 25, 2))

# Show the plot
plt.show()

# using read_excel command read the excel file into datafile from datafile select a column using the column name convert it to list and store somewhere 