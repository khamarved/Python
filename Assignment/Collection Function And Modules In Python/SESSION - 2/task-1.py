#<p>Create a file named 'cricket_innings.py' with a list `overs` holding the runs scored in each of 20 overs by a fictional team, 'Sabarmati Strikers', with every value between 0 and 22. Use a for loop directly on the list to calculate and print the total score and the number of overs in which 10 or more runs were scored.</p>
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
