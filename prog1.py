import pandas as pd

# 1. Combining
df1 = pd.DataFrame({
    'Name': ['John', 'Mary', 'David'],
    'Age': [25, 31, 42]
})

df2 = pd.DataFrame({
    'Name': ['Emily', 'Michael', 'Sarah'],
    'Age': [28, 35, 38]
})

print("Combined Dataset:")
print(pd.concat([df1, df2]))

# 2. Merging
df1 = pd.DataFrame({
    'ID': [1, 2, 3],
    'Name': ['John', 'Mary', 'David']
})

df2 = pd.DataFrame({
    'ID': [1, 2, 3],
    'Age': [25, 31, 42]
})

print("\nMerged Dataset:")
print(pd.merge(df1, df2, on='ID'))

# 3. Reshaping
df = pd.DataFrame({
    'ID': [1, 1, 2, 2],
    'Year': [2018, 2019, 2018, 2019],
    'Sales': [100, 120, 80, 90]
})

print("\nReshaped Dataset:")
print(df.pivot_table(values='Sales', index='ID', columns='Year'))

# 4. Pivoting
df = pd.DataFrame({
    'ID': [1, 2],
    '2018': [100, 80],
    '2019': [120, 90]
})

print("\nPivoted Dataset:")
print(pd.melt(df, id_vars='ID', var_name='Year', value_name='Sales'))
