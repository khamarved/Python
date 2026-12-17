#<p>Finish 'society_register.py' with a report that loops through `register.items()` and the flats inside each wing. For every wing, print the flats, the total dues, the total paid and the outstanding amount, followed by the outstanding amount for the whole society. Run it on your 6 flats and 5 payments and paste the output as a comment at the end of the file. Hint: A flat with no payments yet has no 'payments' key, so check `'payments' in details` first.</p>
#Ans)


def add_flat(register, wing, flat, owner, due):
    if wing not in register:
        register[wing] = {}

    register[wing][flat] = {
        "owner": owner,
        "due": due
    }


def record_payment(register, wing, flat, month, amount):
    if wing not in register or flat not in register[wing]:
        print("Flat not found")
        return

    if "payments" not in register[wing][flat]:
        register[wing][flat]["payments"] = {}

    register[wing][flat]["payments"][month] = amount


register = {}

print("========== SOCIETY REGISTER ==========")

while True:
    wing = input("\nEnter wing name (or 'done' to finish): ")

    if wing.lower() == "done":
        break

    flat = input("Enter flat number: ")
    owner = input("Enter owner name: ")
    due = int(input("Enter pending maintenance due: "))

    add_flat(register, wing, flat, owner, due)


print("\n========== RECORDING PAYMENTS ==========")

record_payment(register, "A", "A101", "January", 200)
record_payment(register, "A", "A101", "February", 100)
record_payment(register, "A", "A103", "January", 100)
record_payment(register, "B", "B101", "January", 100)
record_payment(register, "C", "C101", "January", 300)


print("\n========== SOCIETY PAYMENT REPORT ==========")

society_outstanding = 0

for wing, flats in register.items():
    print("\nWing:", wing)

    wing_dues = 0
    wing_paid = 0

    for flat, details in flats.items():
        total_paid = 0

        if "payments" in details:
            total_paid = sum(details["payments"].values())

        outstanding = details["due"] - total_paid

        wing_dues += details["due"]
        wing_paid += total_paid

        print("\nFlat:", flat)
        print("Owner:", details["owner"])
        print("Total Dues: ₹", details["due"])
        print("Total Paid: ₹", total_paid)
        print("Outstanding: ₹", outstanding)

    wing_outstanding = wing_dues - wing_paid
    society_outstanding += wing_outstanding

    print("\nWing Total Dues: ₹", wing_dues)
    print("Wing Total Paid: ₹", wing_paid)
    print("Wing Outstanding: ₹", wing_outstanding)

print("\n========== WHOLE SOCIETY ==========")
print("Total Outstanding: ₹", society_outstanding)


