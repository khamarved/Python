#<p>Build a nested dictionary named `rooms` in a file named 'pg_room_register.py' for 6 rooms of a fictional PG in Surat. Each key is a room number such as 'R101', and each value is a dictionary with 'occupant' (a name or None), 'rent' (₹4,000 to ₹9,000) and 'sharing' (1, 2 or 3). Loop with `items()` and print one line per room showing the room, the occupant or 'Vacant', and the rent.</p>
#Ans)

rooms = {
    "R101": {
        "occupant": "Rahul",
        "rent": 5000,
        "sharing": 2
    },

    "R102": {
        "occupant": None,
        "rent": 4500,
        "sharing": 1
    },

    "R103": {
        "occupant": "Amit",
        "rent": 7000,
        "sharing": 3
    },

    "R104": {
        "occupant": "Priya",
        "rent": 8500,
        "sharing": 2
    },

    "R105": {
        "occupant": None,
        "rent": 6000,
        "sharing": 2
    },

    "R106": {
        "occupant": "Karan",
        "rent": 9000,
        "sharing": 1
    }
}

print("========== PG ROOM REGISTER ==========")
print("PG Location: Surat")
print("---------------------------------------")

for room, details in rooms.items():

    occupant = details["occupant"]

    if occupant is None:
        occupant = "Vacant"

    rent = details["rent"]

    print("Room:", room,
          "| Occupant:", occupant,
          "| Rent: ₹", rent)

print("---------------------------------------")
