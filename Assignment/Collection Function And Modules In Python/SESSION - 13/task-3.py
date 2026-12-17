#<p>Build `big_expenses` in 'expense_matrix.py', a flat list of (month name, category name, amount) tuples for every amount above ₹5,000, using one list comprehension with two `for` clauses and an `if`. Print it one tuple per line. Hint: In a comprehension with two `for` clauses, the outer loop is written first.</p>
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


big_expenses = [
    (months[i], categories[j], expenses[i][j])
    for i in range(len(months))
    for j in range(len(categories))
    if expenses[i][j] > 5000
]

print("\n========== BIG EXPENSES (ABOVE ₹5000) ==========")

for expense in big_expenses:
    print(expense)
