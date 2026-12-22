from rules.pricing import amount
from rules.checks import check_booking, BookingRejected


bookings = [
    (1, 4, False),
    (2, 6, False),
    (3, 3, True),
    (1, 2, True),
]


with open("rules_log.txt", "a", encoding="utf-8") as log_file:
    for number, (type_no, qty, home_visit) in enumerate(bookings, start=1):
        try:
            check_booking(type_no, qty, home_visit)
            result = f"T{number}: Rs. {amount(type_no, qty, home_visit):,.2f}"

        except BookingRejected as error:
            result = f"T{number}: {error}"

        print(result)
        log_file.write(result + "\n")