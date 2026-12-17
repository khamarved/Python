#<p>Extend 'pg_room_register.py' to update values in place: raise the rent of every room with sharing 1 by 10% (rounded to a whole rupee with `round()`), change the occupant of 'R103' to a new name, and set one occupied room's occupant back to None. Print the register before and after the changes. Hint: A nested value needs two keys, like `rooms['R103']['occupant'] = 'Meera'`.</p>
#Ans)

rooms = {
    "R101": {"occupant": "Rahul", "rent": 5000, "sharing": 2},
    "R102": {"occupant": None, "rent": 4500, "sharing": 1},
    "R103": {"occupant": "Amit", "rent": 7000, "sharing": 3},
    "R104": {"occupant": "Priya", "rent": 8500, "sharing": 2},
    "R105": {"occupant": None, "rent": 6000, "sharing": 2},
    "R106": {"occupant": "Karan", "rent": 9000, "sharing": 1}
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
