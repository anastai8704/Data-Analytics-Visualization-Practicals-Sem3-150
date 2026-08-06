import pandas as pd

# Read datasets
df = pd.read_csv("ipl_matches.csv")
teams = pd.read_csv("teams_info-pr-5.csv")

# Inner Join
inner = pd.merge(df, teams, left_on="winner", right_on="team_name", how="inner")
print("Inner Join")
print(inner.head())

# Left Join
left = pd.merge(df, teams, left_on="winner", right_on="team_name", how="left")
print("\nLeft Join")
print(left.head())

# Statistics
print("\nAverage Attendance :", df["attendance"].mean())

avg_score = (df["team1_score"].mean() + df["team2_score"].mean()) / 2
print("Average Team Score :", avg_score)

highest = max(df["team1_score"].max(), df["team2_score"].max())
print("Highest Team Score :", highest)

lowest = min(df["team1_score"].min(), df["team2_score"].min())
print("Lowest Team Score :", lowest)