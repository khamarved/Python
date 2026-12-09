
from decimal import Decimal


def calculate_amount(vaccine_type, qty, home):
    if vaccine_type == 1:
        amount = Decimal('900') * qty

    elif vaccine_type == 2:
        amount = Decimal('1500') + (Decimal('1200') * (qty - 1))

    elif vaccine_type == 3:
        amount = Decimal('2500') * qty

        if qty >= 3:
            amount = amount * Decimal('0.90')

    else:
        amount = Decimal('0')

    if home:
        amount += Decimal('400')

    return amount.quantize(Decimal('0.01'))
