import pandas as pd
import numpy as np

# Load dataset
data = pd.read_csv('data.csv')
x = data['Values']

# Central Tendency
mean = np.mean(x)
median = np.median(x)
mode = x.mode()[0]

print("Mean:", mean)
print("Median:", median)
print("Mode:", mode)

# Measures of Dispersion
std = np.std(x)
variance = np.var(x)
mean_dev = np.mean(np.abs(x - mean))

q1 = np.percentile(x, 25)
q3 = np.percentile(x, 75)
quartile_dev = (q3 - q1) / 2

print("\nStandard Deviation:", std)
print("Variance:", variance)
print("Mean Deviation:", mean_dev)
print("Quartile Deviation:", quartile_dev)

# Summary
print("\nSummary Statistics:")
print(x.describe())
