import pandas as pd
import matplotlib.pyplot as plt

# ====== LOAD DATA FROM EXCEL ======
df = pd.read_excel("Total_Population_of_Various years.xlsx ") 

# Extract columns
pop_col = "Total Population (in millions)"
years = df["Year"].tolist()
population = df[pop_col].tolist()

# ====== OGIVE (CUMULATIVE FREQUENCY CURVE) ======
df["Cumulative Population"] = df[pop_col].cumsum()
print(df)
plt.figure(figsize=(8, 5))
plt.plot(df["Year"], df["Cumulative Population"], marker='o', linestyle='-', color='blue')

plt.title("Ogive (Cumulative Population Over the Years)")
plt.xlabel("Year")
plt.ylabel("Cumulative Population (millions)")
plt.grid(True)
plt.show()

# ====== PIE CHART ======
plt.figure(figsize=(7, 7))
plt.pie(
    population,
    labels=years,
    autopct="%1.1f%%",
    startangle=90
)

plt.title("Population Distribution Across Years")
plt.show()
