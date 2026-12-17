#<p>Create 'tuition_fee_book.py' with two lists of 8 entries for a fictional tuition class: `students` (names) and `fees` (monthly fee in ₹, between 800 and 2,500). Use `zip()` to convert them into a dictionary named `fee_book`, then loop with `items()` and print one 'name: ₹fee' line per student.</p>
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


fee_book = dict(zip(students, fees))

print("========== TUITION FEE BOOK ==========")

for name, fee in fee_book.items():
    print(name + ": ₹" + str(fee))

print("--------------------------------------")
