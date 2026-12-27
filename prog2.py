import pandas as pd

# 1. String Manipulation
df = pd.DataFrame({
    'Name': ['John Smith', 'Mary Johnson', 'David Lee'],
    'Address': ['123 Main St', '456 Elm St', '789 Oak St']
})

print("Original Dataset:")
print(df)

df['Name'] = df['Name'].str.lower().str.upper().str.strip()
df['Address'] = df['Address'].str.lower().str.upper().str.strip()

df['Name'] = df['Name'].str.replace('John', 'Jonathan')
df['Address'] = df['Address'].str.replace('St', 'Street')

print("\nString Manipulation:")
print(df)

# 2. Regular Expressions
df = pd.DataFrame({
    'Email': ['john@example.com', 'mary@example.org', 'david@example.net'],
    'Phone': ['123-456-7890', '098-765-4321', '555-123-4567']
})

# Extract domain
df['Domain'] = df['Email'].str.extract(r'@(.+)', expand=False)

# Validate phone
df['Valid Phone'] = df['Phone'].str.contains(
    r'^\d{3}-\d{3}-\d{4}$', regex=True
)

print("\nValidate Phone Number:")
print(df)

# Extract phone parts
df[['Area Code', 'Prefix', 'Line Number']] = df['Phone'].str.extract(
    r'(\d{3})-(\d{3})-(\d{4})'
)

print("\nExtract Phone Numbers:")
print(df)
