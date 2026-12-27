import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import norm, binom, poisson, bernoulli

# Load dataset
data = pd.read_csv('data.csv')
x = data['Values']

mean = np.mean(x)
std = np.std(x)

# Normal Distribution
normal = norm(mean, std).rvs(size=len(x))
plt.hist(normal, bins=30, density=True)
plt.title("Normal Distribution")
plt.show()

# Binomial Distribution
binomial = binom(10, 0.5).rvs(size=len(x))
plt.hist(binomial, bins=30, density=True)
plt.title("Binomial Distribution")
plt.show()

# Poisson Distribution
pois = poisson(5).rvs(size=len(x))
plt.hist(pois, bins=30, density=True)
plt.title("Poisson Distribution")
plt.show()

# Bernoulli Distribution
bern = bernoulli(0.5).rvs(size=len(x))
plt.hist(bern, bins=30, density=True)
plt.title("Bernoulli Distribution")
plt.show()

# Analysis
print("\nAnalysis of Results")

for name, values in [
    ("Normal", normal),
    ("Binomial", binomial),
    ("Poisson", pois),
    ("Bernoulli", bern)
]:
    print(name, "Mean =", np.mean(values),
          "Standard Deviation =", np.std(values))
