#<p>Finish 'kirana_bill.py' by building a list `premium_items` with the names of items priced above ₹100, arranging it A to Z with `.sort()`, and printing it under 'Premium items'. Make sure at least 3 of your items cost more than ₹100. Run the whole program and paste the output as a comment at the end of the file. Hint: `.sort()` returns None, so write `premium_items.sort()` on its own line.</p>
#Ans)

items = ["Rice", "Wheat", "Sugar", "Milk",
         "Oil", "Tea", "Salt", "Biscuits"]

prices = [49.5, 142.75, 45.0, 28.5,
          112.75, 185.0, 20.0, 30.5]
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

premium_items = []
for item, price in zip(items, prices):
    if price > 100:
        premium_items.append(item)
premium_items.sort()

print("\n===== PREMIUM ITEMS =====")

for item in premium_items:
    print(item)

print("=================================")


