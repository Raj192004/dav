# Data visualization libraries in Python.

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
# Sample data
data = {
"Student": ["A", "B", "C", "D", "E"],
"Maths": [78, 85, 90, 88, 76],
"Science": [82, 79, 91, 87, 80]
}
df = pd.DataFrame(data)
# -------------------------
# HISTOGRAM
# -------------------------
plt.hist(df["Maths"], bins=5, color="skyblue", edgecolor="black")
plt.title("Histogram of Maths Marks")
plt.xlabel("Marks")
plt.ylabel("Frequency")
plt.show()
# -------------------------
# BAR CHART
# -------------------------
plt.bar(df["Student"], df["Science"], color="green")
plt.title("Bar Chart of Science Marks")
plt.xlabel("Student")
plt.ylabel("Marks")
plt.show()
# -------------------------
# PIE CHART
# -------------------------
plt.pie(df["Maths"], labels=df["Student"], autopct="%1.1f%%")
plt.title("Pie Chart of Maths Marks")
plt.show()
# -------------------------
# BOX PLOT
# -------------------------
plt.boxplot(df[["Maths", "Science"]])
plt.xticks([1, 2], ["Maths", "Science"])
plt.title("Box Plot of Marks")
plt.ylabel("Marks")
plt.show()
# -------------------------

# VIOLIN PLOT (Seaborn)
# -------------------------
sns.violinplot(data=df[["Maths", "Science"]])
plt.title("Violin Plot of Marks")
plt.show()
# -------------------------
# REGRESSION PLOT (Seaborn)
# -------------------------
sns.regplot(x="Maths", y="Science", data=df)
plt.title("Regression Plot: Maths vs Science")
plt.show()