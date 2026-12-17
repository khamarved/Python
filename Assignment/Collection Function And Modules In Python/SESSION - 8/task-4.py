#<p>Finish 'loan_emi_calculator.py' with a while-loop menu (1 Quick EMI, 2 Full summary, 3 Exit) that asks for the principal, annual rate and years and calls the matching function. Test with ₹2,00,000 at 10.5% for 3 years, ₹8,00,000 at 11% for 10 years, and menu choice 9, which must print an error message. Paste the three outputs as a comment at the end of the file. Hint: `input()` returns text; convert it with `float()` or `int()` first.</p>
#Ans)

def monthly_emi(principal, annual_rate=10.5, years=3):

    r = annual_rate / 12 / 100
    n = years * 12

    emi = (principal * r * (1 + r) ** n) / ((1 + r) ** n - 1)

    return emi


def loan_summary(principal, annual_rate=10.5, years=3, fee_percent=1):

    emi = monthly_emi(
        principal=principal,
        annual_rate=annual_rate,
        years=years
    )

    total_payable = emi * years * 12
    total_interest = total_payable - principal
    processing_fee = principal * fee_percent / 100

    return (
        round(emi, 2),
        round(total_payable, 2),
        round(total_interest, 2),
        round(processing_fee, 2)
    )

while True:

    print("\n========== LOAN EMI CALCULATOR ==========")
    print("1. Quick EMI")
    print("2. Full Summary")
    print("3. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:

        principal = float(input("Enter principal amount: ₹"))
        annual_rate = float(input("Enter annual interest rate: "))
        years = int(input("Enter loan duration in years: "))

        emi = monthly_emi(
            principal=principal,
            annual_rate=annual_rate,
            years=years
        )

        print("Monthly EMI: ₹", round(emi, 2))

    elif choice == 2:

        principal = float(input("Enter principal amount: ₹"))
        annual_rate = float(input("Enter annual interest rate: "))
        years = int(input("Enter loan duration in years: "))

        emi, total_payable, total_interest, processing_fee = loan_summary(
            principal=principal,
            annual_rate=annual_rate,
            years=years
        )

        print("\n========== FULL LOAN SUMMARY ==========")
        print("Monthly EMI: ₹", emi)
        print("Total Payable: ₹", total_payable)
        print("Total Interest: ₹", total_interest)
        print("Processing Fee: ₹", processing_fee)

    elif choice == 3:

        print("Thank you! Exiting Loan EMI Calculator.")
        break

    else:

        print("Invalid choice! Please select 1, 2 or 3.")

