
from hardware_shop import stock, pricing

inventory = {}
stock.add_item(inventory, "Hammer", 10, 250)
stock.add_item(inventory, "Screwdriver", 3, 120)
stock.add_item(inventory, "Drill Machine", 4, 2500)
stock.add_item(inventory, "Paint Brush", 15, 80)
stock.add_item(inventory, "Wrench", 5, 300)
stock.add_item(inventory, "Nails", 2, 50)

low_items = stock.low_stock(inventory)

print("========== LOW STOCK ITEMS ==========")

for item in low_items:
    print(item)

cart = {
    "Hammer": 2,
    "Screwdriver": 1,
    "Paint Brush": 3
}

total = pricing.cart_total(inventory, cart)

print("\n========== SHOPPING BILL ==========")
print("Cart:", cart)
print("Total Amount Including GST: ₹", total)
