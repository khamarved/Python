#<p>Write a function `monthly_emi(principal, annual_rate, years)` in a file named 'loan_emi_calculator.py' that returns the monthly EMI using EMI = P x r x (1 + r)^n / ((1 + r)^n - 1), where r is the annual rate divided by 12 and by 100, and n is years x 12. Call it with positional arguments for ₹5,00,000 at 9% for 5 years and print the EMI rounded to 2 decimals. Hint: `**` is the power operator; your answer should be close to ₹10,379.18.</p>
#Ans)

def monthly_emi(principal, annual_rate, years):

    r = annual_rate / 12 / 100

    n = years * 12

    emi = (principal * r * (1 + r) ** n) / ((1 + r) ** n - 1)

    return emi


emi = monthly_emi(500000, 9, 5)

print("Monthly EMI: ₹", round(emi, 2))
