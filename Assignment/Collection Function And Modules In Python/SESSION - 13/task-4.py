#<p>Finish 'expense_matrix.py' by building `savings_plan`, a nested list in which the transport and entertainment amounts are cut by 10% (rounded to a whole rupee) and the other columns stay the same, using a nested comprehension with a conditional expression. Print the old and new total for every month. Paste the output as a comment at the end of the file. Constraint: Do not use `append()` or loops outside comprehensions for this step.</p>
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

print("\n========== BIG EXPENSES ==========")

for expense in big_expenses:
    print(expense)


savings_plan = [
    [
        round(amount * 0.9) if c in (1, 3) else amount
        for c, amount in enumerate(row)
    ]
    for row in expenses
]

print("\n========== SAVINGS PLAN ==========")

for i in range(len(months)):
    old_total = sum(expenses[i])
    new_total = sum(savings_plan[i])

    print(months[i])
    print("Old Total: ₹", old_total)
    print("New Total: ₹", new_total)


