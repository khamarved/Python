#<p>Add a list `status` of 8 strings, each 'Paid' or 'Pending', to 'tuition_fee_book.py'. Build a dictionary `paid_status` from `students` and `status` using a for loop with `range(len(students))` instead of `zip()`. Then print the names of all students whose status is 'Pending'. Hint: Add each pair with `paid_status[students[i]] = status[i]`.</p>
#Ans)

students = [
    "Rahul",
    "Priya",
    "Amit",
    "Neha",
    "Karan",
    "Meera",
    "Rohan",
    "Anjali"
]

fees = [
    1200,
    1500,
    1800,
    1000,
    2200,
    2000,
    1400,
    2500
]

status = [
    "Paid",
    "Pending",
    "Paid",
    "Pending",
    "Paid",
    "Pending",
    "Paid",
    "Pending"
]


fee_book = dict(zip(students, fees))

print("========== TUITION FEE BOOK ==========")

for name, fee in fee_book.items():
    print(name + ": ₹" + str(fee))

paid_status = {}

for i in range(len(students)):
    paid_status[students[i]] = status[i]


print("\n========== PENDING STUDENTS ==========")

for name, student_status in paid_status.items():
    if student_status == "Pending":
        print(name)
print("--------------------------------------")
