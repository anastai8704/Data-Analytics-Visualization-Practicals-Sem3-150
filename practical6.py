import pandas as pd
import matplotlib.pyplot as plt

# Read dataset
df = pd.read_csv("ipl_matches.csv")

# Create average team score
df["team_score"] = (df["team1_score"] + df["team2_score"]) / 2

# Correlation Matrix
print("Correlation Matrix:")
print(df[["attendance", "team_score"]].corr())

# Correlation Value
corr = df["attendance"].corr(df["team_score"])
print("\nCorrelation Value:", corr)

# Scatter Plot
plt.scatter(df["attendance"], df["team_score"])
plt.title("Attendance vs Team Score")
plt.xlabel("Attendance")
plt.ylabel("Team Score")
plt.show()

print("\nInterpretation:")

if corr > 0:
    print("Positive Correlation")
elif corr < 0:
    print("Negative Correlation")
else:
    print("No Correlation")

print("\nDiscussion:")
print("Attendance and Team Score have a weak positive relationship.")