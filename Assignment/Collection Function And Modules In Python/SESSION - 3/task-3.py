#<p>Add a 'Top 3 costliest items' section to 'kirana_bill.py'. Combine `line_totals` and `items` with `zip()` into a list of (amount, name) tuples, order it from highest to lowest with `sorted()` and `reverse=True`, and print the first three. Hint: Tuples are compared from the first element, so the amount must come first. Constraint: Do not use the `key` argument.</p>
#Ans)

items = ["Rice", "Wheat", "Sugar", "Milk",
         "Oil", "Tea", "Salt", "Biscuits"]

prices = [49.5, 42.75, 45.0, 28.5,
          112.75, 85.0, 20.0, 30.5]
qty = [2, 3, 1, 4, 2, 1, 2, 3]
gst_rate = 5
line_totals = []
grand_total = 0
total_gst = 0

print("========== KIRANA BILL ==========")
print("Item\t\tPrice\tQty\tAmount")
print("---------------------------------")

for item, price, quantity in zip(items, prices, qty):

    amount = round(price * quantity, 2)

    gst = round(amount * gst_rate / 100, 2)

    final_amount = round(amount + gst, 2)

    line_totals.append(final_amount)

    grand_total += final_amount
    total_gst += gst

    print(item, "\t\t", price, "\t", quantity, "\t", final_amount)

print("---------------------------------")
print("Total GST: ₹", round(total_gst, 2))
print("Bill Total: ₹", round(grand_total, 2))
print("=================================")

combined = list(zip(line_totals, items))

sorted_items = sorted(combined, reverse=True)

print("\n===== TOP 3 COSTLIEST ITEMS =====")

for amount, name in sorted_items[:3]:
    print(name, "- ₹", amount)

print("=================================")
