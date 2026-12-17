#<p>Add a nested list `by_category` to 'expense_matrix.py' with 4 inner lists, each holding one category's 6 monthly amounts, built with a nested list comprehension. Print each category's name with its total. Hint: The outer comprehension runs over the column numbers `range(4)`, and the inner one picks `row[c]` from every row.</p>
#Ans)

expenses = [
    [3000, 1200, 8000, 1500],   # January
    [3500, 1000, 8000, 2000],   # February
    [2800, 1500, 8000, 1800],   # March
    [4000, 1200, 8000, 2500],   # April
    [3200, 1000, 8000, 1500],   # May
    [3800, 1400, 8000, 2200]    # June
]

months = ["January", "February", "March", "April", "May", "June"]

categories = ["Food", "Transport", "Rent Share", "Entertainment"]

month_totals = [sum(row) for row in expenses]

print("========== MONTHLY EXPENSE TOTALS ==========")

for i in range(len(months)):
    print(months[i], ": ₹", month_totals[i])

by_category = [
    [row[c] for row in expenses]
    for c in range(4)
]

print("\n========== CATEGORY EXPENSE TOTALS ==========")

for i in range(len(categories)):
    print(categories[i], ": ₹", sum(by_category[i]))
