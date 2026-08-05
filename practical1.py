import pandas as pd

# Read CSV file
df = pd.read_csv("ipl_matches.csv")

# First 10 records
print(df.head(10))

# Last 10 records
print(df.tail(10))

# Dataset dimensions
print("Shape:", df.shape)

# Column names
print("Columns:")
print(df.columns)

# Data types
print("Data Types:")
print(df.dtypes)

# Dataset information
print("Information:")
print(df.info())

# Descriptive statistics
print("Statistics:")
print(df.describe())

# Save backup
df.to_csv("ipl_backup-pr-1.csv", index=False)

print("Backup Saved Successfully")