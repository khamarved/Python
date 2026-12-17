
import library_utils as lib

register = []

while True:
    print("\n========== LIBRARY MENU ==========")
    print("1. Issue book")
    print("2. Return book and show fine")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        member = input("Enter member name: ")
        title = input("Enter book title: ")
        issue_day = int(input("Enter issue day: "))

        lib.issue_book(register, member, title, issue_day)

        print("Book issued successfully!")

    elif choice == "2":
        member = input("Enter member name: ")
        title = input("Enter book title: ")
        return_day = int(input("Enter return day: "))

        found_book = None

        for book in register:
            if book["member"] == member and book["title"] == title:
                found_book = book
                break

        if found_book is not None:
            late_days = lib.days_late(
                found_book["issue_day"],
                return_day
            )

            fine = lib.fine_amount(late_days)

            print("Book:", title)
            print("Loan period:", lib.LOAN_DAYS, "days")
            print("Days late:", late_days)
            print("Fine amount: ₹", fine)

            register.remove(found_book)

        else:
            print("Book record not found!")

    elif choice == "3":
        print("Exiting Library System. Thank you!")
        break

    else:
        print("Invalid choice! Please select 1, 2 or 3.")
