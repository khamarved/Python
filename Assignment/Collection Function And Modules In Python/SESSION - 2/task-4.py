#<p>Finish 'cricket_innings.py' by printing the over number in which the running total first reached 50, 100 and 150, or 'not reached' when it never did. Run the program for your 20-over list and for a second list of only 8 overs, so that it works with any list length. Paste both outputs as a comment at the end of the file. Hint: Use `len(overs)` instead of the number 20.</p>
#Ans)


def process_innings(overs):

    total_score = 0
    high_scoring_overs = 0

    for runs in overs:
        total_score += runs

        if runs >= 10:
            high_scoring_overs += 1

    print("\nTeam: Sabarmati Strikers")
    print("Total Score:", total_score)
    print("Overs with 10 or more runs:", high_scoring_overs)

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

    reached_50 = None
    reached_100 = None
    reached_150 = None

    for i in range(len(overs)):

        if cumulative[i] >= 50 and reached_50 is None:
            reached_50 = i + 1

        if cumulative[i] >= 100 and reached_100 is None:
            reached_100 = i + 1

        if cumulative[i] >= 150 and reached_150 is None:
            reached_150 = i + 1

    print("\nMilestone Scores:")
    print("50 Runs:", reached_50 if reached_50 is not None else "not reached")
    print("100 Runs:", reached_100 if reached_100 is not None else "not reached")
    print("150 Runs:", reached_150 if reached_150 is not None else "not reached")


overs = [8, 12, 6, 15, 9, 18, 7, 11, 14, 5,
         20, 8, 13, 10, 6, 17, 9, 22, 12, 16]

print("========== 20 OVERS ==========")
process_innings(overs)


short_overs = [8, 12, 6, 15, 9, 18, 7, 11]

print("\n========== 8 OVERS ==========")
process_innings(short_overs)

