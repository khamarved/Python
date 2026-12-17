#4.)<p>Finish 'gym_members.py' with a while-loop menu (1 Show all, 2 Update fee by name, 3 Remove by name, 4 Exit). Test by updating a member's fee to ₹1,800, removing one member, and removing the unknown name 'Zoya', which must print 'Member not found'. Paste the outputs as a comment at the end of the file. Hint: Loop with `range(len(members))` to find the record whose name matches.</p>
#Ans)

members = [
    ["Ved", 18, "Ahmedabad", 1400, True],
    ["Rahul", 22, "Maninagar", 1500, False],
    ["Priya", 25, "Ahmedabad", 1200, True],
    ["Amit", 30, "Rajkot", 1800, True],
    ["Neha", 21, "Ahmedabad", 1500, False],
    ["Karan", 27, "Satellite", 2000, True]
]
for member in members[:]:
    if member[4] == False:
        members.remove(member)
while True:
    print("\n===== GYM MEMBERSHIP MENU =====")
    print("1. Show All Members")
    print("2. Update Fee by Name")
    print("3. Remove Member by Name")
    print("4. Exit")
    choice = input("Enter your choice: ")
    if choice == "1":
        print("\nGYM MEMBERS DETAILS")
        for member in members:
            print(member)

    elif choice == "2":
        name = input("Enter member name: ")
        found = False
        for i in range(len(members)):
            if members[i][0].lower() == name.lower():
                members[i][3] = 1800
                print("Fee updated successfully!")
                print("Updated Record:", members[i])
                found = True
                break
        if found == False:
            print("Member not found")
    elif choice == "3":
        name = input("Enter member name: ")
        found = False
        for i in range(len(members)):
            if members[i][0].lower() == name.lower():
                removed = members.pop(i)
                print("Member removed successfully!")
                print("Removed:", removed)
                found = True
                break
        if found == False:
            print("Member not found")
    elif choice == "4":
        print("Thank you! Program exited.")
        break
    else:
        print("Invalid choice! Please try again.")


