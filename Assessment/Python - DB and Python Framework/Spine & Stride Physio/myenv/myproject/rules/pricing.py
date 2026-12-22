
RATES = {
    1: 450,
    2: 600,
    3: {
        "first": 900,
        "additional": 500
    }
}


def amount(type_no, qty, home_visit=False):
    if type_no == 1:
        total = RATES[1] * qty

    elif type_no == 2:
        total = RATES[2] * qty
        if qty >= 6:
            total *= 0.90

    elif type_no == 3:
        total = RATES[3]["first"] + RATES[3]["additional"] * (qty - 1)
        if home_visit:
            total += 250 * qty

    else:
        raise ValueError("Invalid service type")

    return round(total, 2)
