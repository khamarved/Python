#<p>Add a lambda to 'canteen_lambdas.py' that is `True` only for vegetarian items priced at ₹60 or less. Use it with `filter()` on `menu` and print the items that remain. Make sure at least 3 items pass and at least 3 fail the test. Hint: `filter()` also returns an iterator, so convert it with `list()`.</p>
#Ans)


menu = [
    ("Dosa", 60, True),
    ("Burger", 80, True),
    ("Pizza", 120, True),
    ("Sandwich", 50, True),
    ("Waffle", 70, False),
    ("Cold Coffee", 90, True),
    ("Cheese Sandwich", 110, False),
    ("French Fries", 60, True)
]
update_menu = lambda item: (
    item[0].upper(),
    round(item[1] * 1.05, 2)
)

updated_menu = list(map(update_menu, menu))

print("========== MENU WITH GST ==========")
for item in updated_menu:
    print(item)

is_affordable_veg = lambda item: item[2] == True and item[1] <= 60

filtered_menu = list(filter(is_affordable_veg, menu))

print("\n========== VEGETARIAN ITEMS UNDER ₹60 ==========")
for item in filtered_menu:
    print(item)
