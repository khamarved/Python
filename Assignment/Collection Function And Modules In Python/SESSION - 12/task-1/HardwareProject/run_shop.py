
from hardware_shop import stock

inventory = {}

# Add 6 fictional hardware items
stock.add_item(inventory, "Hammer", 10, 250)
stock.add_item(inventory, "Screwdriver", 3, 120)
stock.add_item(inventory, "Drill Machine", 4, 2500)
stock.add_item(inventory, "Paint Brush", 15, 80)
stock.add_item(inventory, "Wrench", 5, 300)
stock.add_item(inventory, "Nails", 2, 50)

# Find low-stock items
low_items = stock.low_stock(inventory)

print("========== HARDWARE SHOP INVENTORY ==========")

print("Low Stock Items:")

for item in low_items:
    print(item)
