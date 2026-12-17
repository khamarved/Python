#2.)<p>Extend 'gym_members.py' to update values: raise the fee of every member from Ahmedabad by ₹200, mark one member inactive by changing the last field of their record, and change the city of another member to 'Rajkot'. Print the full list afterwards. Hint: In `members[2][3] = 1500`, the first index picks the record and the second picks the field. Constraint: Change values by index; do not rebuild the list.</p>
#Ans)

members = [
    ["Ved", 18, "Ahmedabad", 1200, True],
    ["Rahul", 22, "Maninagar", 1500, True],
    ["Priya", 25, "Ahmedabad", 1000, True],
    ["Amit", 30, "Bopal", 1800, True],
    ["Neha", 21, "Ahmedabad", 1300, True],
    ["Karan", 27, "Satellite", 2000, True]
]
for member in members:
    if member[2] == "Ahmedabad":
        member[3] = member[3] + 200
members[1][4] = False
members[3][2] = "Rajkot"
print("UPDATED GYM MEMBERS DETAILS")
print("----------------------------")

for member in members:
    print(member)
