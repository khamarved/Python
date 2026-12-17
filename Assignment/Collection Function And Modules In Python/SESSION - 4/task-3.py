#<p>Write a function `reschedule(routes, index, new_time)` in 'train_timetable.py' that returns a new `routes` tuple in which only the route at that index has the new departure time. If the index is not valid, print 'Invalid route number' and return `routes` unchanged. Print the old and new tuples to show the change. Constraint: Do not assign to a tuple; convert with `list()` and back with `tuple()`.</p>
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

print("========== OLD TRAIN ROUTES ==========")
for route in routes:
    print(route)
new_routes = reschedule(routes, 1, "09:30")
print("\n========== NEW TRAIN ROUTES ==========")

for route in new_routes:
    print(route)
print("\n========== INVALID ROUTE TEST ==========")
invalid_routes = reschedule(routes, 10, "12:00")
print("Routes unchanged:", invalid_routes == routes)
