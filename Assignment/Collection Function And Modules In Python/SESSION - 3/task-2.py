#<p>Extend 'kirana_bill.py' to add 5% GST on every line. Build a new list `line_totals` with a loop, where each GST-inclusive line amount is rounded to 2 decimals, and print the bill total and the total GST. Hint: Round each line before adding it to the total, so that the printed lines add up to the printed total.</p>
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
print("Item\t\tPrice\tQty\tGST Amount")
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
