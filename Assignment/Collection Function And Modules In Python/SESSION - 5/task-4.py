#<p>Finish 'pg_room_register.py' by asking the user for a room number and printing that room's occupant and monthly bill, or 'Vacant' for a vacant room. Test with a vacant room, an occupied room with all three meals, and 'R999', which must print 'Room not found'. Paste the three outputs as a comment at the end of the file. Hint: Check `if room in rooms:` before reading the key. Constraint: Do not use try/except.</p>
#Ans)


rooms = {
    "R101": {
        "occupant": "Rahul", "rent": 5000, "sharing": 2,
        "meals": {"breakfast": True, "lunch": True, "dinner": True}
    },
    "R102": {
        "occupant": None, "rent": 4500, "sharing": 1,
        "meals": {"breakfast": True, "lunch": False, "dinner": False}
    },
    "R103": {
        "occupant": "Amit", "rent": 7000, "sharing": 3,
        "meals": {"breakfast": True, "lunch": True, "dinner": False}
    },
    "R104": {
        "occupant": "Priya", "rent": 8500, "sharing": 2,
        "meals": {"breakfast": False, "lunch": True, "dinner": True}
    },
    "R105": {
        "occupant": None, "rent": 6000, "sharing": 2,
        "meals": {"breakfast": True, "lunch": True, "dinner": True}
    },
    "R106": {
        "occupant": "Karan", "rent": 9000, "sharing": 1,
        "meals": {"breakfast": True, "lunch": False, "dinner": True}
    }
}

def display_register():
    print("\n========== PG ROOM REGISTER ==========")
    print("PG Location: Surat")
    print("---------------------------------------")

    for room, details in rooms.items():
        occupant = details["occupant"]

        if occupant is None:
            occupant = "Vacant"

        print("Room:", room, "| Occupant:", occupant,
              "| Rent: ₹", details["rent"])

    print("---------------------------------------")

print("BEFORE CHANGES")
display_register()


for room, details in rooms.items():
    if details["sharing"] == 1:
        details["rent"] = round(details["rent"] * 1.10)

rooms["R103"]["occupant"] = "Meera"
rooms["R101"]["occupant"] = None

print("\nAFTER CHANGES")
display_register()

meal_rates = {"breakfast": 30,"lunch": 60,"dinner": 60}

print("\n========== MONTHLY BILLS ==========")

for room, details in rooms.items():
    if details["occupant"] is not None:

        daily_meal_cost = 0

        for meal, rate in meal_rates.items():
            if details["meals"][meal]:
                daily_meal_cost += rate

        monthly_meal_cost = daily_meal_cost * 30
        monthly_bill = details["rent"] + monthly_meal_cost

        print(
            "Room:", room,
            "| Occupant:", details["occupant"],
            "| Meal Charges: ₹", monthly_meal_cost,
            "| Total Bill: ₹", monthly_bill
        )

print("\n========== ROOM BILL CHECK ==========")

room_number = input("Enter room number: ")

if room_number in rooms:
    details = rooms[room_number]
    occupant = details["occupant"]

    if occupant is None:
        print("Vacant")
    else:
        daily_meal_cost = 0

        for meal, rate in meal_rates.items():
            if details["meals"][meal]:
                daily_meal_cost += rate

        monthly_meal_cost = daily_meal_cost * 30
        monthly_bill = details["rent"] + monthly_meal_cost

        print("Occupant:", occupant)
        print("Monthly Bill: ₹", monthly_bill)

else:
    print("Room not found")


