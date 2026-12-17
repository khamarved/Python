#<p>Extend 'cricket_innings.py' to loop with `range(len(overs))` and print 'Over N: runs' for every over, with N starting at 1. Then print the over number with the highest runs and the over number with the lowest runs; for a tie, report the first one. Constraint: Do not use `max()`, `min()`, `sum()` or `enumerate()`; use a loop and indexing.</p>
#Ans) 

overs = [8, 12, 6, 15, 9, 18, 7, 11, 14, 5,
         20, 8, 13, 10, 6, 17, 9, 22, 12, 16]

total_score = 0
high_scoring_overs = 0

for runs in overs:
    total_score += runs

    if runs >= 10:
        high_scoring_overs += 1

print("Team: Sabarmati Strikers")
print("Total Score:", total_score)
print("Overs with 10 or more runs:", high_scoring_overs)

for i in range(len(overs)):
    print("Over", i + 1, ":", overs[i])

highest_runs = overs[0]
lowest_runs = overs[0]

highest_over = 1
lowest_over = 1

for i in range(len(overs)):
    if overs[i] > highest_runs:
        highest_runs = overs[i]
        highest_over = i + 1

    if overs[i] < lowest_runs:
        lowest_runs = overs[i]
        lowest_over = i + 1

print("Highest Scoring Over:", highest_over, "-", highest_runs, "runs")
print("Lowest Scoring Over:", lowest_over, "-", lowest_runs, "runs")
