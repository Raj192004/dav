# 1. Data analytics libraries in Python.
# # 1) Pandas
import pandas as pd

data = {'Name': ['Alice', 'Bob', 'Charlie'], 'Age': [25, 30, 35]}
df = pd.DataFrame(data)

filtered_df = df[df['Age'] > 25]
print("Filtered Data:\n", filtered_df)

# 2) NumPy
import numpy as np

arr = np.array([1, 2, 3, 4, 5])
mean_value = np.mean(arr)
print("Mean:", mean_value)

# 3) Matplotlib
import matplotlib.pyplot as plt

x = [1, 2, 3, 4, 5]
y = [2, 4, 6, 8, 10]

plt.plot(x, y)
plt.title("Line Plot")
plt.xlabel("X-axis")
plt.ylabel("Y-axis")
plt.show()

# 4) Seaborn
import seaborn as sns

data = {'A': [1, 2, 3, 4], 'B': [2, 3, 4, 5]}
df = pd.DataFrame(data)

sns.scatterplot(x='A', y='B', data=df)
plt.title("Seaborn Scatter Plot")
plt.show()

# 5) Scikit-learn
from sklearn.linear_model import LinearRegression

X = np.array([[1], [2], [3], [4]])
y = np.array([2.2, 4.3, 6.1, 8.0])

model = LinearRegression()
model.fit(X, y)

prediction = model.predict([[5]])
print("Prediction:", prediction)

# 6) SciPy
from scipy.stats import norm

x = 1
prob_density = norm.pdf(x, loc=0, scale=1)
print("Probability Density:", prob_density)

# 7) Plotly (FIXED)
!pip install plotly

import plotly.express as px

data = {'Name': ['Alice', 'Bob', 'Charlie'], 'Score': [85, 90, 95]}
df_plotly = pd.DataFrame(data)

fig = px.bar(df_plotly, x='Name', y='Score', title='Student Scores')
fig.show()

# 8) Statsmodels 
import statsmodels.api as sm

X = np.array([1, 2, 3, 4])
y = np.array([2.2, 4.3, 6.1, 8.0])

X = sm.add_constant(X)
model = sm.OLS(y, X).fit()

print(model.summary())

# 9) TensorFlow 
!pip install tensorflow

import tensorflow as tf

tensor = tf.constant([[1, 2], [3, 4]])
print("Tensor:\n", tensor)

////////////////////////////////////////