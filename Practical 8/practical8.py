import pandas as pd
import matplotlib.pyplot as plt

# Read dataset
df = pd.read_csv("ipl_matches.csv")

# Team Score
df["team_score"] = (df["team1_score"] + df["team2_score"]) / 2

# 1. Bar Chart - Matches Won by Team
df["winner"].value_counts().plot(kind="bar")
plt.title("Matches Won by Team")
plt.show()

# 2. Pie Chart - Toss Decisions
df["toss_decision"].value_counts().plot(kind="pie", autopct="%1.1f%%")
plt.title("Toss Decisions")
plt.ylabel("")
plt.show()

# 3. Histogram - Attendance
plt.hist(df["attendance"], bins=10)
plt.title("Attendance")
plt.xlabel("Attendance")
plt.ylabel("Frequency")
plt.show()

# 4. Line Chart - Matches per Season
df["season"].value_counts().sort_index().plot(kind="line", marker="o")
plt.title("Matches per Season")
plt.xlabel("Season")
plt.ylabel("Matches")
plt.show()

# 5. Scatter Plot - Attendance vs Team Score
plt.scatter(df["attendance"], df["team_score"])
plt.title("Attendance vs Team Score")
plt.xlabel("Attendance")
plt.ylabel("Team Score")
plt.show()

# 6. Horizontal Bar Chart - Top 10 Player of the Match
df["player_of_match"].value_counts().head(10).plot(kind="barh")
plt.title("Top 10 Player of the Match Winners")
plt.xlabel("Awards")
plt.show()