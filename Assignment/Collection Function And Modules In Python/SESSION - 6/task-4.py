#<p>Finish 'tuition_fee_book.py' with a function `lists_to_dict(keys, values)` that returns the dictionary, but prints 'Lists differ in length' and returns an empty dictionary when the two lists have different lengths. Use it for `ledger`. Test with your 8 names and 8 fees, and with 8 names and 7 fees. Paste both outputs as a comment at the end of the file. Hint: `len()` works on lists.</p>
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

def lists_to_dict(keys, values):

    if len(keys) != len(values):
        print("Lists differ in length")
        return {}

    result = {}

    for i in range(len(keys)):
        result[keys[i]] = values[i]

    return result

fee_book = lists_to_dict(students, fees)

paid_status = lists_to_dict(students, status)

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

print("\n========== TEST 1 ==========")

test_names = students
test_fees = fees

test_result = lists_to_dict(test_names, test_fees)
print(test_result)


print("\n========== TEST 2 ==========")

short_fees = fees[:7]

test_result = lists_to_dict(test_names, short_fees)
print(test_result)


