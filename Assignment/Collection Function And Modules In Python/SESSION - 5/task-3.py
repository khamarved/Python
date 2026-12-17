#<p>Add a 'meals' dictionary inside each room's dictionary in 'pg_room_register.py', with the keys 'breakfast', 'lunch' and 'dinner' set to True or False. Then print a monthly bill line for every occupied room: the rent plus ₹30 a day for breakfast, ₹60 for lunch and ₹60 for dinner, for a 30-day month. Hint: `rooms['R101']['meals']['lunch']` reads three levels deep.</p>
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
            if details["meals"][meal] == True:
                daily_meal_cost += rate

        monthly_meal_cost = daily_meal_cost * 30
        monthly_bill = details["rent"] + monthly_meal_cost

        print(
            "Room:", room,
            "| Occupant:", details["occupant"],
            "| Rent: ₹", details["rent"],
            "| Meal Charges: ₹", monthly_meal_cost,
            "| Total Bill: ₹", monthly_bill
        )
