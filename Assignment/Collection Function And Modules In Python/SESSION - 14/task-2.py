#<p>Add a function `record_payment(register, wing, flat, month, amount)` to 'society_register.py' that creates a 'payments' dictionary inside the flat's dictionary on the first payment, then stores month: amount in it. Print 'Flat not found' for an unknown wing or flat. Record 5 payments, including two months for one flat and one for a flat that does not exist. Constraint: Do not use try/except.</p>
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

record_payment(register, "A", "A101", "January", 500)
record_payment(register, "A", "A101", "February", 500)
record_payment(register, "A", "A102", "January", 400)
record_payment(register, "B", "B101", "January", 600)
record_payment(register, "C", "C101", "January", 300)


print("\n========== FINAL REGISTER ==========")

for wing, flats in register.items():
    print("\nWing:", wing)

    for flat, details in flats.items():
        print(flat, details)
