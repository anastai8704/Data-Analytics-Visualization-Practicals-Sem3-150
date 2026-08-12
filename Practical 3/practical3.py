import pandas as pd

# Read dataset
df = pd.read_csv("ipl_matches.csv")

# Check missing values
print(df.isnull().sum())

# Replace missing values
df["player_of_match"] = df["player_of_match"].fillna("Unknown")
df["attendance"] = df["attendance"].fillna(df["attendance"].mean())
df["city"] = df["city"].fillna("Unknown")

# Convert venue to lowercase
df["venue"] = df["venue"].str.lower()

# Remove punctuation
df["venue"] = df["venue"].str.replace(r"[^\w\s]", "", regex=True)

# Remove extra spaces
df["venue"] = df["venue"].str.strip()

# Extract year from date
df["year"] = pd.to_datetime(df["date"]).dt.year

print(df.head())