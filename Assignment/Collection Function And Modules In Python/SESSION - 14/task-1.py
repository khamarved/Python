#<p>Create 'society_register.py' with a function `add_flat(register, wing, flat, owner, due)` that stores {'owner': owner, 'due': due} at `register[wing][flat]`, creating the wing's inner dictionary only if the wing is new. Use a while loop that asks for these details, ends when the wing is entered as 'done', and builds `register` for a fictional society. Test with 6 flats in at least 2 wings. Hint: `if wing not in register: register[wing] = {}`.</p>
#Ans)


def add_flat(register, wing, flat, owner, due):
    if wing not in register:
        register[wing] = {}

    register[wing][flat] = {
        "owner": owner,
        "due": due
    }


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

print("\n========== FINAL REGISTER ==========")

for wing, flats in register.items():
    print("\nWing:", wing)

    for flat, details in flats.items():
        print(
            flat,
            "Owner:", details["owner"],
            "Due: ₹", details["due"]
        )
