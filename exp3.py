# Multiple Linear Regression in Python
import numpy as np
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
np.random.seed(0)
X = np.linspace(0, 10, 50).reshape(-1, 1)
y1 = 2*X.flatten() + 3 + np.random.randn(50)*0.5
y2 = -1.5*X.flatten() + 20 + np.random.randn(50)*0.5
y3 = 0.5*X.flatten() + 5 + np.random.randn(50)*0.5
# Train model
model1 = LinearRegression().fit(X, y1)
model2 = LinearRegression().fit(X, y2)
model3 = LinearRegression().fit(X, y3)
# Predict
p1 = model1.predict(X)
p2 = model2.predict(X)
p3 = model3.predict(X)
# Plot data
plt.scatter(X, y1)
plt.scatter(X, y2)
plt.scatter(X, y3)
# Plot regression lines
plt.plot(X, p1, label="Line 1")
plt.plot(X, p2, label="Line 2")
plt.plot(X, p3, label="Line 3")
plt.title("Multiple Regression Lines")
plt.xlabel("X")
plt.ylabel("Y")
plt.legend()
plt.show()