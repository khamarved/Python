#<p>Finish 'canteen_lambdas.py' with a function `order_total(prices)` that uses `reduce()` with a lambda to add up the prices of an order, and a second lambda with a conditional expression that takes ₹15 off only when the total is above ₹200. Test with orders totalling ₹180, ₹200 and ₹260, and paste the outputs as a comment at the end of the file. Hint: Import it with `from functools import reduce`. Constraint: Each lambda must hold one expression only.</p>
#Ans)


from functools import reduce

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


def order_total(prices):
    total = reduce(lambda a, b: a + b, prices)

    apply_discount = lambda amount: amount - 15 if amount > 200 else amount

    return apply_discount(total)

order1 = order_total([100, 80])
order2 = order_total([100, 100])
order3 = order_total([100, 100, 60])

print("\n========== ORDER TOTALS ==========")
print("Order 1 Total: ₹", order1)
print("Order 2 Total: ₹", order2)
print("Order 3 Total: ₹", order3)

