import pandas as pd
from sklearn.preprocessing import LabelEncoder, MinMaxScaler, StandardScaler

# Read dataset
df = pd.read_csv("ipl_matches.csv")

# Label Encoding
le = LabelEncoder()
df["winner"] = le.fit_transform(df["winner"])
df["toss_decision"] = le.fit_transform(df["toss_decision"])

# One-Hot Encoding
df = pd.get_dummies(df, columns=["city"])

# Normalize attendance
mms = MinMaxScaler()
df["attendance_normalized"] = mms.fit_transform(df[["attendance"]])

# Standardize attendance
ss = StandardScaler()
df["attendance_standardized"] = ss.fit_transform(df[["attendance"]])

# Compare values
print(df[["attendance", "attendance_normalized", "attendance_standardized"]].head())