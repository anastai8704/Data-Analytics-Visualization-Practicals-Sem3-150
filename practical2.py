import pandas as pd

# Read dataset
df = pd.read_csv("ipl_matches.csv")

# Find duplicate records
print("Duplicates:", df.duplicated().sum())

# Remove duplicates
df = df.drop_duplicates()

# Convert column names to lowercase
df.columns = df.columns.str.lower()

# Remove leading/trailing spaces
df = df.apply(lambda x: x.str.strip() if x.dtype == "object" else x)

# Standardize team names
df["winner"] = df["winner"].replace({
    "RCB": "Royal Challengers Bangalore",
    "MI": "Mumbai Indians",
    "CSK": "Chennai Super Kings"
})

# Check unique winner names
print(df["winner"].unique())

# Save cleaned dataset
df.to_csv("ipl_cleaned-pr-2.csv", index=False)

print("Cleaned Dataset Saved Successfully")