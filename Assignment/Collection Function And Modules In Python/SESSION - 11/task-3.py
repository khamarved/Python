#<p>Add `random.randint()` and `random.random()` to 'tiffin_delivery_desk.py'. Give every order an ID between 1000 and 9999, printed as 'TF-1234', and run a lucky draw: if `random.random()` is below 0.2, the order gets ₹50 off. Print the random value rounded to 2 decimals and whether the discount applied. Hint: `random.random()` returns a float from 0.0 up to, but not including, 1.0.</p>
#Ans)


import math
import random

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

order_id = random.randint(1000, 9999)

lucky_value = random.random()

if lucky_value < 0.2:
    discount = 50
    discount_applied = "Yes"
else:
    discount = 0
    discount_applied = "No"
print("\n========== ORDER DETAILS ==========")
print("Order ID: TF-" + str(order_id))
print("Total Tiffins:", tiffins)
print("Bags Needed:", bags_needed)
print("Free Tiffins Earned:", free_tiffins)
print("Delivery Charge: ₹", delivery_charge)

print("Lucky Draw Value:", round(lucky_value, 2))
print("Discount Applied:", discount_applied)
print("Discount Amount: ₹", discount)
