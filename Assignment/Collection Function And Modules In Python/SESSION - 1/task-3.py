#3.) <p>Add a clean-up step to 'gym_members.py' that removes every inactive member from `members` using `remove()`, then removes the record at index 0 using `pop()` and prints it as 'Removed: ...'. Make at least 2 members inactive before testing. Hint: Removing items while looping over the same list skips elements, so loop over a copy such as `members[:]` or first collect the records to remove.</p>
#Ans)

members = [
    ["Ved", 18, "Ahmedabad", 1200, True],
    ["Rahul", 22, "Maninagar", 1500, True],
    ["Priya", 25, "Ahmedabad", 1000, True],
    ["Amit", 30, "Bopal", 1800, True],
    ["Neha", 21, "Ahmedabad", 1300, True],
    ["Karan", 27, "Satellite", 2000, True]
]
members[1][4] = False
members[4][4] = False
for member in members[:]:
    if member[4] == False:
        members.remove(member)
removed_member = members.pop(0)
print("Removed:", removed_member)
print("\nFINAL GYM MEMBERS LIST")
print("----------------------")

for member in members:
    print(member)
