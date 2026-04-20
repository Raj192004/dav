# Time Series Analysis of Sales in Python

import pandas as pd
import matplotlib.pyplot as plt
data = { "Date": ["2024-01-01","2024-01-02","2024-01-03","2024-01-04","2024-01-05"],
"Sales": [100, 120, 130, 125, 150] }
df = pd.DataFrame(data)
df["Date"] = pd.to_datetime(df["Date"])
df.set_index("Date", inplace=True)
print(df)
plt.figure(figsize=(12,5))
plt.plot(df.index, df["Sales"], marker='o')
plt.title("Time Series Analysis of Sales")
plt.xlabel("Date")
plt.ylabel("Sales")
plt.grid(True)
plt.show()