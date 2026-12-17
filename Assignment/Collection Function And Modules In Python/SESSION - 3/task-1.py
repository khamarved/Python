#<p>Create 'kirana_bill.py' with three lists of 8 grocery items: `items` (names), `prices` (₹ per unit, such as 49.5 or 112.75) and `qty` (1 to 5). Use `zip()` to loop through all three lists together and print each item with its line amount (price x quantity) rounded to 2 decimals with `round()`. Hint: `zip(items, prices, qty)` gives one tuple per row. Constraint: Do not use `range()` or indexes.</p>
#Ans)

items = ["Rice", "Wheat", "Sugar", "Milk",
         "Oil", "Tea", "Salt", "Biscuits"]

prices = [49.5, 42.75, 45.0, 28.5,
          112.75, 85.0, 20.0, 30.5]

qty = [2, 3, 1, 4, 2, 1, 2, 3]

print("========== KIRANA BILL ==========")
print("Item\t\tPrice\tQty\tAmount")
print("---------------------------------")

grand_total = 0

for item, price, quantity in zip(items, prices, qty):

    amount = round(price * quantity, 2)

    print(item, "\t\t", price, "\t", quantity, "\t", amount)

    grand_total += amount

print("---------------------------------")
print("Grand Total: ₹", round(grand_total, 2))
print("=================================")
