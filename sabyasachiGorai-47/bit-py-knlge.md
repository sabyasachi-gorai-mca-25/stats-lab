import or from .. import both are used to bring external code (libraries/modules) into your python file.

### libraries-> A library is a collection of many modules grouped together to solve bigger problems.
- Pandas, NumPy, Scipy → These are libraries.
- Each of them contains lots of modules inside.

### modules-> A module is just one Python file (.py) that contains functions, classes, or variables. like math.py, random, os, sys etc.

## what happens when we import ?
When you import:

- Python finds the module in your environment
- Loads it into memory
- Adds it to your program’s namespace

import pandas
→ adds pandas into namespace.

from scipy.stats import gmean
→ adds only gmean into namespace. 


- import pandas as pd # handels excel/csv 
- import numpy as np # for calculations


1. See the first few rows
print(df.head())
2. See the last few rows
print(df.tail())
3. Check number of rows and columns
print(df.shape)
- Example output: (30, 5) → 30 rows, 5 columns
See all column names
print(df.columns)
5. Describe numeric data (mean, median, std, etc.)
print(df.describe())
6. Select a single column
Example: suppose column name is "Literacy Rate"
df["Literacy Rate"]
7. Convert a column to a list
data = df["Literacy Rate"].tolist()
print(data)



## What is ddof in np.std()?

- ddof means Delta Degrees of Freedom.

1️⃣ Population Standard Deviation

- Used when you have the entire population.
Formula divides by N

- np.std(data, ddof=0)   # default

2️⃣ Sample Standard Deviation

- Used when you have a sample, not full population.
Formula divides by N - 1

- np.std(data, ddof=1)

This corrects the bias in sample variance — called Bessel’s correction.

Use ddof=1 → Sample Standard Deviation

- When your data is just a sample, not the whole population.

- Used in almost all real-world statistics.

Use ddof=0 → Population Standard Deviation

- When your data is the entire population.