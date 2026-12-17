#<p>Finish 'train_timetable.py' with a function `fare(route)` that returns the fare rounded to 2 decimals: distance x ₹1.20 for non-AC and distance x ₹2.10 for AC. Print a fare table with train name, from city, to city and fare for all 6 routes. Test `reschedule` with index 2 and index 8 and paste all outputs as a comment at the end of the file.</p>
#Ans)

routes = (
    ("Sabarmati Express", "Ahmedabad", "Mumbai", "06:30", 525, True),
    ("Royal Gujarat", "Ahmedabad", "Jaipur", "08:15", 680, False),
    ("Deccan Star", "Mumbai", "Pune", "10:45", 192, True),
    ("Ganga Express", "Delhi", "Varanasi", "14:20", 780, True),
    ("Desert Queen", "Jaipur", "Jodhpur", "16:30", 335, False),
    ("Southern Express", "Chennai", "Bengaluru", "21:00", 350, True)
)


def reschedule(routes, index, new_time):

    if index < 0 or index >= len(routes):
        print("Invalid route number")
        return routes

    routes_list = list(routes)

    selected_route = list(routes_list[index])

    selected_route[3] = new_time

    routes_list[index] = tuple(selected_route)

    new_routes = tuple(routes_list)

    return new_routes

def fare(route):

    distance = route[4]
    ac_available = route[5]

    if ac_available == True:
        rate = 2.10
    else:
        rate = 1.20

    total_fare = distance * rate

    return round(total_fare, 2)

print("========== TRAIN TIMETABLE ==========")

for route in routes:
    print(route)

print("\n========== ROUTE SLICING ==========")

for route in routes:
    print("Train:", route[0])
    print("Cities:", route[1:3])
    print("Last Two Fields:", route[-2:])

print("\nFirst Three Routes:")
print(routes[:3])

print("\nEvery Second Route:")
print(routes[::2])
print("\n========== RESCHEDULE TEST 1 ==========")

print("Old Routes:")
print(routes)

new_routes = reschedule(routes, 2, "11:30")

print("\nNew Routes:")
print(new_routes)

print("\n========== RESCHEDULE TEST 2 ==========")

invalid_routes = reschedule(routes, 8, "12:00")

print("Routes Unchanged:", invalid_routes == routes)
print("\n========== TRAIN FARE TABLE ==========")

print("Train Name\t\tFrom\t\tTo\t\tFare")
print("-----------------------------------------------")

for route in routes:
    print(
        route[0], "\t",
        route[1], "\t",
        route[2], "\t",
        "₹", fare(route)
    )

print("===============================================")

