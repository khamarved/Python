#1.) <p>Create a file named 'gym_members.py' with a list called `members` holding 6 member records for a fictional gym in Ahmedabad. Each record is itself a list of mixed types: name (string), age (integer), city (string), monthly fee in ₹ (number) and active status (True or False). Print one line per member showing every field, reading each field by its index.</p>
#Ans)

members = [
    ["Ved", 18, "Ahmedabad", 1200, True],
    ["Rahul", 22, "Maninagar", 1500, True],
    ["Priya", 25, "Nikol", 1000, False],
    ["Amit", 30, "Bopal", 1800, True],
    ["Neha", 21, "Vastral", 1300, True],
    ["Karan", 27, "Satellite", 2000, False]
]
print("GYM MEMBERS DETAILS")
print("--------------------")

for member in members:
    print(
        "Name:", member[0],
        "| Age:", member[1],
        "| City:", member[2],
        "| Monthly Fee: ₹", member[3],
        "| Active:", member[4]
    )
