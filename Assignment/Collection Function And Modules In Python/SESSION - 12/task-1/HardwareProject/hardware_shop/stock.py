
def add_item(inventory, name, qty, price):
    inventory[name] = {
        "qty": qty,
        "price": price
    }


def low_stock(inventory, limit=5):
    return [
        name
        for name, details in inventory.items()
        if details["qty"] <= limit
    ]
