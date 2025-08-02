import pandas as pd

# Read CSV
df = pd.read_csv('J:\VS Code\Pandas Project\Project 1\employees.csv')

# Check missing values          
print(df.isnull().sum())

# Fill numeric columns
df['Age'].fillna(df['Age'].mean(), inplace=True)
df['Salary'].fillna(df['Salary'].mean(), inplace=True)

# Fill text columns
df.fillna('Unknown', inplace=True)

# Add new column
df['Bonus'] = df['Age'] * 1.5

# Convert JoinDate to datetime
df['JoinDate'] = pd.to_datetime(df['JoinDate'], errors='coerce')

# Clean string case
df['Name'] = df['Name'].str.title()
df['Department'] = df['Department'].str.title()

# Save
df.to_csv('employees_cleaned.csv', index=False)