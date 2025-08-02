import pandas as pd

# Load the CSV
df = pd.read_csv('J:\VS Code\Pandas Project\Project 2\ecommerce_sales.csv')

# Show missing values
print(df.isnull().sum())

# Fill numeric columns
df['Price'].fillna(df['Price'].mean(), inplace=True)
df['Quantity'].fillna(df['Quantity'].mean(), inplace=True)

# Fill text columns
df.fillna('Unknown', inplace=True)

# Calculate TotalAmount
df['TotalAmount'] = df['Price'] * df['Quantity']

# Clean string formatting
df['CustomerName'] = df['CustomerName'].str.title()
df['Product'] = df['Product'].str.title()

# Convert OrderDate to datetime
df['OrderDate'] = pd.to_datetime(df['OrderDate'], errors='coerce')

df.to_csv('ecommerce_cleaned.csv', index=False)