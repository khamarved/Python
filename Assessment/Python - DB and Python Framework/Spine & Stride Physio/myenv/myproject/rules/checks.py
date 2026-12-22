
import re


class BookingRejected(Exception):
    pass


MAX_QUANTITY = {
    1: 10,
    2: 12,
    3: 8
}


def valid_phone(text):
    return isinstance(text, str) and bool(
        re.fullmatch(r"[6-9][0-9]{9}", text)
    )


def check_booking(type_no, qty, home_visit=False):
    try:
        type_no = int(type_no)
    except (TypeError, ValueError):
        raise BookingRejected("Invalid service type.")

    if type_no not in MAX_QUANTITY:
        raise BookingRejected("Invalid service type.")

    try:
        qty = int(qty)
    except (TypeError, ValueError):
        raise BookingRejected(
            f"Quantity must be 1 to {MAX_QUANTITY[type_no]}."
        )

    if qty < 1 or qty > MAX_QUANTITY[type_no]:
        raise BookingRejected(
            f"Quantity must be 1 to {MAX_QUANTITY[type_no]}."
        )

    if home_visit and type_no != 3:
        raise BookingRejected(
            "Home visits are only for post-surgery rehab."
        )
