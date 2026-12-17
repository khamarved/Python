#<p>Create a file named 'train_timetable.py' with a tuple `routes` holding 6 route tuples. Each route is a mixed tuple: train name (a fictional name), from city, to city, departure time as an 'HH:MM' string, distance in km (integer) and AC available (True or False). Use real Indian cities. Print each route as one readable line.</p>
#Ans)

routes = (
    ("Sabarmati Express", "Ahmedabad", "Mumbai", "06:30", 525, True),

    ("Royal Gujarat", "Ahmedabad", "Jaipur", "08:15", 680, False),

    ("Deccan Star", "Mumbai", "Pune", "10:45", 192, True),

    ("Ganga Express", "Delhi", "Varanasi", "14:20", 780, True),

    ("Desert Queen", "Jaipur", "Jodhpur", "16:30", 335, False),

    ("Southern Express", "Chennai", "Bengaluru", "21:00", 350, True)
)

print("========== INDIAN TRAIN TIMETABLE ==========")

for route in routes:

    print(
        "Train:", route[0],
        "| From:", route[1],
        "| To:", route[2],
        "| Departure:", route[3],
        "| Distance:", route[4], "km",
        "| AC Available:", route[5]
    )

print("============================================")
