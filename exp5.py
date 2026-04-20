# Implementation of ARIMA model in python / R.
#ARIMA
# !pip install statsmodels

import pandas as pd
import matplotlib.pyplot as plt
from statsmodels.tsa.arima.model import ARIMA

data = [100, 105, 110, 108, 115, 120, 125, 130, 128, 135]
series = pd.Series(data)

model = ARIMA(series, order=(1,1,1))
model_fit = model.fit()

forecast = model_fit.forecast(steps=3)

print("Forecasted Values:")
print(forecast)

plt.plot(series, label="Original")
plt.plot(range(len(series), len(series)+3), forecast, label="Forecast")
plt.legend()
plt.title("ARIMA Model")
plt.xlabel("Time")
plt.ylabel("Value")
plt.show()
