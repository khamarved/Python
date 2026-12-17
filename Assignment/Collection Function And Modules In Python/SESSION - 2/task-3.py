#<p>Add a list `cumulative` to 'cricket_innings.py' that holds the running total after each over, built with a loop over `range(len(overs))` and `append()`. Print each over's running total next to its runs. Hint: For index `i` above 0, the running total is `cumulative[i - 1] + overs[i]`; the first over is just `overs[0]`.</p>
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

cumulative = []

for i in range(len(overs)):
    if i == 0:
        cumulative.append(overs[0])
    else:
        cumulative.append(cumulative[i - 1] + overs[i])

print("\nOver-wise Scorecard:")

for i in range(len(overs)):
    print("Over", i + 1, "Runs:", overs[i],
          "Running Total:", cumulative[i])
