
from hardware_shop import (
    add_item,
    low_stock,
    gst_amount,
    cart_total,
    shop_name
)

inventory = {}

add_item(inventory, "Hammer", 10, 250)
add_item(inventory, "Screwdriver", 3, 120)
add_item(inventory, "Drill Machine", 4, 2500)
add_item(inventory, "Paint Brush", 15, 80)
add_item(inventory, "Wrench", 5, 300)
add_item(inventory, "Nails", 2, 50)

print("==========", shop_name, "==========")

print("\nLow Stock Items:")

for item in low_stock(inventory):
    print(item)

cart1 = {
    "Hammer": 2,
    "Screwdriver": 1,
    "Paint Brush": 3
}

print("\n========== VALID CART ==========")
total1 = cart_total(inventory, cart1)
print("Cart Total Including GST: ₹", total1)

cart2 = {
    "Drill Machine": 1,
    "Electric Saw": 2,
    "Nails": 1
}

print("\n========== CART WITH MISSING ITEM ==========")
total2 = cart_total(inventory, cart2)
print("Cart Total Including GST: ₹", total2)


