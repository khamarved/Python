import library_utils

issue_day = 10
return_day = 31

late_days = library_utils.days_late(issue_day, return_day)

fine = library_utils.fine_amount(late_days)

print("Days Late:", late_days)
print("Fine Amount: ₹", fine)