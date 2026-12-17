#<p>Create 'expense_matrix.py' with a nested list `expenses` of 6 rows (January to June) and 4 columns (food, transport, rent share, entertainment), with every amount between ₹500 and ₹15,000. Use a list comprehension to build `month_totals`, one total per row, and print each month with its total. Hint: `[sum(row) for row in expenses]`; `sum()` adds up the numbers in a list.</p>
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

month_totals = [sum(row) for row in expenses]

print("========== MONTHLY EXPENSE REPORT ==========")

for i in range(len(months)):
    print(months[i], ": ₹", month_totals[i])
