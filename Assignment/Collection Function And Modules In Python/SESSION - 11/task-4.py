#<p>Finish 'tiffin_delivery_desk.py' with a loop that takes 3 orders and prints a bill for each: order ID, distance, bags, free tiffins, delivery charge, discount and total at ₹70 for each paid tiffin. Test with a customer at (3, 4) for 10 tiffins, at (12, 5) for 23 tiffins and at (0, 0) for 1 tiffin. Paste the outputs as a comment at the end of the file; the random parts will differ on every run.</p>
#Ans)   

import math
import random

for order in range(1, 4):

    print("\n========== ORDER", order, "==========")

    x = int(input("Enter customer x coordinate (0 to 20): "))
    y = int(input("Enter customer y coordinate (0 to 20): "))

    distance = math.sqrt(x ** 2 + y ** 2)

    if distance <= 5:
        delivery_charge = 0
    else:
        delivery_charge = math.ceil(distance) * 10

    tiffins = int(input("Enter number of tiffins (1 to 40): "))

    bags_needed = math.ceil(tiffins / 4)
    free_tiffins = math.floor(tiffins / 5)

    order_id = random.randint(1000, 9999)

    lucky_value = random.random()

    if lucky_value < 0.2:
        discount = 50
    else:
        discount = 0
    food_total = tiffins * 70
    total = food_total + delivery_charge - discount

    print("\n========== CUSTOMER BILL ==========")
    print("Order ID: TF-" + str(order_id))
    print("Delivery Distance:", round(distance, 1), "km")
    print("Paid Tiffins:", tiffins)
    print("Bags Needed:", bags_needed)
    print("Free Tiffins:", free_tiffins)
    print("Delivery Charge: ₹", delivery_charge)
    print("Lucky Draw Value:", round(lucky_value, 2))
    print("Discount: ₹", discount)
    print("Total Amount: ₹", total)
    print("===================================")
