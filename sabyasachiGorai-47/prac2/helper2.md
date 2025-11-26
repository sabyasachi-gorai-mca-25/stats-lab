Great — you're using **VS Code Codespaces**, which **doesn’t have GUI support by default**, so `plt.show()` won't open a plot window. But the good news is:

✅ **You *can* show plots inside VS Code using Jupyter notebooks**, even inside a Codespace.

---

## ✅ Option 1 (Recommended): Use a Jupyter Notebook in Codespace

This is the **cleanest way** to view plots in a non-GUI environment like Codespaces.

---

### ✅ Step-by-Step Instructions

---

### 🔹 Step 1: Install Jupyter and required packages

Open your **terminal in the Codespace** and run:

```bash
pip install notebook pandas matplotlib openpyxl
```

---

### 🔹 Step 2: Open a Jupyter notebook in VS Code

1. In VS Code (inside the Codespace), click the **"Explorer"** tab.
2. Click **New File** → name it: `prac2.ipynb`
3. It will open as a notebook with code cells.
4. Make sure the **Python interpreter** is selected at the top (it should auto-detect).

---

### 🔹 Step 3: Paste and run your code

Paste this code cell-by-cell (or all at once) into the notebook:

```python
import pandas as pd
import matplotlib.pyplot as plt

# Read Excel file
df = pd.read_excel('primary_sector_data.xlsx')

# Extract data
data_1983 = df[df['Year'] == 1983]['Primary_Sector_Middle_Edu']
data_1993 = df[df['Year'] == 1993]['Primary_Sector_Middle_Edu']

# Plot the box plot
plt.figure(figsize=(8, 6))
plt.boxplot([data_1983, data_1993], tick_labels=['1983', '1993-94'], patch_artist=True)
plt.title('Box Plot of Primary Sector Employment (Middle Educated) by Year')
plt.ylabel('Percentage (%)')
plt.grid(True)
plt.show()
```

---

### 🔹 Step 4: Run the cell

Click the **play button** on the left side of the cell or press `Shift + Enter`.

✅ You will **see the box plot directly inside the notebook output**.

---

## 📝 Optional: If your Excel file is not uploaded yet

You can **upload the Excel file** `primary_sector_data.xlsx` like this:

1. In the **Explorer sidebar** of VS Code, click the "Upload Files" button (📤).
2. Choose your Excel file from your computer.
3. It will appear in the root directory of the Codespace.

---

## ✅ Result

You can now:

* View the plot directly inside the notebook
* Avoid saving as an image
* Use GUI-like functionality without needing an actual GUI

---

Let me know if you want me to give you a version of the notebook with **data creation** included, in case you don’t want to upload Excel manually.
