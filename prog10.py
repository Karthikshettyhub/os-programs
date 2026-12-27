import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.decomposition import PCA
from sklearn.preprocessing import StandardScaler

# Load dataset
data = pd.read_csv('wisconsin.csv')
data = data.drop('target', axis=1)

# Scale data
scaled = StandardScaler().fit_transform(data)

# Apply PCA
pca = PCA(n_components=2)
result = pca.fit_transform(scaled)

# Explained Variance
print("Explained Variance Ratio:", pca.explained_variance_ratio_)

# PCA Graph
plt.scatter(result[:, 0], result[:, 1])
plt.title("PCA of Wisconsin Dataset")
plt.xlabel("Component 1")
plt.ylabel("Component 2")
plt.show()

# Cumulative Variance Graph
plt.plot(np.cumsum(pca.explained_variance_ratio_))
plt.title("Cumulative Explained Variance")
plt.xlabel("Components")
plt.ylabel("Variance")
plt.show()

# Analysis
print("\nAnalysis of Results")
print("Original Data Shape:", data.shape)
print("PCA Data Shape:", result.shape)
print("Components:", pca.n_components_)
print("Explained Variance:", pca.explained_variance_ratio_)
print("Singular Values:", pca.singular_values_)
print("PCA Components:", pca.components_)
