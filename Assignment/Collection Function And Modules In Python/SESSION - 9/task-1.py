#<p>Create 'canteen_lambdas.py' with a list `menu` of 8 tuples for a fictional college canteen: (item name, price in ₹, is_veg True or False). Write one lambda that takes a menu tuple and returns a tuple of the item name in capitals and its price with 5% GST rounded to 2 decimals. Use `map()` with it and print the results. Hint: `map()` returns an iterator; wrap it in `list()` before printing.</p>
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

print("========== COLLEGE CANTEEN MENU ==========")

for item in updated_menu:
    print("Item:", item[0], "| Price with GST: ₹", item[1])
