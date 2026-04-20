# Data Analytics with Python and R

import pandas as pd
import numpy as np

data = {
    'Name': ['A', 'B', 'C', 'D'],
    'Age': [20, 21, 19, 22],
    'Marks': [85, 90, 78, 88]
}

df = pd.DataFrame(data)

print("Dataset:\n", df)

# Data Manipulation

# Add new column using NumPy
df['Bonus'] = np.array([5, 10, 3, 7])

# Filter data
filtered_df = df[df['Marks'] > 80]

print("\nFiltered Data (Marks > 80):\n", filtered_df)

# Descriptive Statistics

print("\nStatistical Summary:\n", df.describe())

# Mean using NumPy
print("\nMean Marks:", np.mean(df['Marks']))

# Median
print("Median Marks:", np.median(df['Marks']))

# Standard Deviation
print("Standard Deviation:", np.std(df['Marks']))
