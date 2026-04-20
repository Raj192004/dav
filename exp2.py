# Simple Linear Regression in Python
# Import libraries

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
data = {
"YearsExperience": [1, 2, 3, 4, 5, 6, 7],
"Salary": [30000, 35000, 40000, 50000, 55000, 65000, 70000]
}
df = pd.DataFrame(data)
X = df[["YearsExperience"]]
y = df["Salary"]
model = LinearRegression()
model.fit(X, y)
predicted_salary = model.predict([[8]])
print("Predicted salary for 8 years experience:", predicted_salary[0])
plt.scatter(X, y, color="blue")
plt.plot(X, model.predict(X), color="red")
plt.title("Simple Linear Regression")
plt.xlabel("Years of Experience")
plt.ylabel("Salary")
plt.show()