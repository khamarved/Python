#<p>Extend 'tiffin_delivery_desk.py' to price an order. Ask for the number of tiffins (1 to 40) and print the bags needed (4 tiffins per bag, rounded up with `math.ceil()`), the free tiffins earned (1 for every 5 full tiffins, with `math.floor()`) and the delivery charge (₹10 per started km, using `math.ceil()` on the distance, ₹0 if free delivery).</p>
#Ans)

import math

x = int(input("Enter customer x coordinate (0 to 20): "))
y = int(input("Enter customer y coordinate (0 to 20): "))

distance = math.sqrt(x ** 2 + y ** 2)

print("\nDelivery Distance:", round(distance, 1), "km")

if distance <= 5:
    print("Free delivery")
    delivery_charge = 0
else:
    print("Delivery charges applicable")
    delivery_charge = math.ceil(distance) * 10

tiffins = int(input("\nEnter number of tiffins (1 to 40): "))

bags_needed = math.ceil(tiffins / 4)

free_tiffins = math.floor(tiffins / 5)

print("\n========== ORDER DETAILS ==========")
print("Total Tiffins:", tiffins)
print("Bags Needed:", bags_needed)
print("Free Tiffins Earned:", free_tiffins)
print("Delivery Charge: ₹", delivery_charge)
