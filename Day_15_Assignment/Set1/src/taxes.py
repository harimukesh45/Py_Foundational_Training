from functools import partial


def calculate_tax(amount, rate):
    return amount * rate / 100


# State tax calculators

tn_tax = partial(calculate_tax, rate=5)

kerala_tax = partial(calculate_tax, rate=10)

karnataka_tax = partial(calculate_tax, rate=15)