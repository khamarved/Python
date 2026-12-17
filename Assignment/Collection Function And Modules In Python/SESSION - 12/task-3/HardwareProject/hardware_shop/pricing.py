
def gst_amount(price, rate=18):
    return price * rate / 100


def cart_total(inventory, cart):
    total = 0

    for name, quantity in cart.items():

        if name in inventory:
            price = inventory[name]["price"]

            item_total = price * quantity
            gst = gst_amount(item_total)

            total += item_total + gst

        else:
            print(name, "is not available in inventory. Skipping.")

    return round(total, 2)
