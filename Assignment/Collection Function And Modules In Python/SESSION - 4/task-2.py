#<p>Extend 'train_timetable.py' to use slicing. For every route, print the two cities with `route[1:3]` and the last two fields with `route[-2:]`. Then print the first three routes with `routes[:3]` and every second route with a step of 2. Hint: The end index of a slice is excluded, so `route[1:3]` stops before index 3.</p>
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

print("\n========== ROUTE SLICING ==========")
for route in routes:

    print("\nTrain:", route[0])

    print("Two Cities:", route[1:3])

    print("Last Two Fields:", route[-2:])
print("\n========== FIRST THREE ROUTES ==========")
print(routes[:3])
print("\n========== EVERY SECOND ROUTE ==========")
print(routes[::2])
print("\n========================================")
