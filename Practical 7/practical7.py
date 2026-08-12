import pandas as pd
from scipy.stats import ttest_ind, chi2_contingency

# Read dataset
df = pd.read_csv("ipl_matches.csv")

# Null and Alternative Hypothesis
print("Null Hypothesis (H0): Mean scores of Team1 and Team2 are equal.")
print("Alternative Hypothesis (H1): Mean scores of Team1 and Team2 are different.\n")

# Independent T-Test
t_stat, p_value = ttest_ind(df["team1_score"], df["team2_score"])

print("T-Test")
print("T-Statistic:", t_stat)
print("P-Value:", p_value)

if p_value < 0.05:
    print("Reject Null Hypothesis")
else:
    print("Accept Null Hypothesis")

# Chi-Square Test
table = pd.crosstab(df["toss_decision"], df["winner"])

chi2, p, dof, expected = chi2_contingency(table)

print("\nChi-Square Test")
print("Chi-Square Value:", chi2)
print("P-Value:", p)

if p < 0.05:
    print("Reject Null Hypothesis")
else:
    print("Accept Null Hypothesis")