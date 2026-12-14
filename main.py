import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
import string

frame = pd.read_csv('Calibration_Rod3_030826.csv', header=None)
frame = frame.iloc[:100, :]
frame.columns = list(string.ascii_uppercase[:frame.shape[1]])

means = frame.mean()
sems = frame.std() / np.sqrt(len(frame))

x = np.arange(len(means)) * 50
coeffs = np.polyfit(x, means, deg=1)
fit_line = np.polyval(coeffs, x)

plt.errorbar(x, means, yerr=sems, fmt='o', capsize=5)
plt.plot(x, fit_line, 'r-', label=f'y = {coeffs[0]:.3e}x + {coeffs[1]:.3e}')
plt.xlabel("Mass (mg)")
plt.ylabel("Voltage (V)")
plt.title("Rod Calibration")
plt.legend()
plt.show()

slope, intercept = coeffs
print(f"Slope: {slope}")
print(f"Intercept: {intercept}")