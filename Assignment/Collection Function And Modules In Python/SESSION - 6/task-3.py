#<p>Combine the two dictionaries in 'tuition_fee_book.py' into one nested dictionary `ledger`, where each student maps to {'fee': ..., 'status': ...}. Build it with a loop over `fee_book.items()`. Print the total pending amount in ₹ and the number of students who have paid.</p>
#Ans)


students = [
    "Rahul", "Priya", "Amit", "Neha",
    "Karan", "Meera", "Rohan", "Anjali"
]

fees = [
    1200, 1500, 1800, 1000,
    2200, 2000, 1400, 2500
]

status = [
    "Paid", "Pending", "Paid", "Pending",
    "Paid", "Pending", "Paid", "Pending"
]


fee_book = dict(zip(students, fees))


paid_status = {}

for i in range(len(students)):
    paid_status[students[i]] = status[i]

ledger = {}

for name, fee in fee_book.items():
    ledger[name] = {
        "fee": fee,
        "status": paid_status[name]
    }

print("========== TUITION FEE LEDGER ==========")

for name, details in ledger.items():
    print(
        name,
        "| Fee: ₹", details["fee"],
        "| Status:", details["status"]
    )


pending_amount = 0
paid_count = 0

for name, details in ledger.items():
    if details["status"] == "Pending":
        pending_amount += details["fee"]

    elif details["status"] == "Paid":
        paid_count += 1

print("\n========== FEE SUMMARY ==========")
print("Total Pending Amount: ₹", pending_amount)
print("Number of Students Paid:", paid_count)
