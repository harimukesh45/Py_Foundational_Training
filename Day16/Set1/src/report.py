from ast import Return
from collections import Counter
from statistics import mode
from src.exception import InvalidAmountError

def generate_report(payments):

    success =[]
    errors = []

    for payment_id, amount, modes in payments:
        try:
            amount = float(amount)

            if amount <= 0:
                raise InvalidAmountError(
                    "Amount must be positive"
                )
        except (ValueError, InvalidAmountError,KeyError) as e:
            errors.append(type(e).__name__)

        else:
            success.append((payment_id, amount, modes))


    failures = Counter(errors)

    rep = {mode for pid, amounts, mode in success}
    mode_totals = {
    mode: sum(
        amount for pid, amount, m in success
        if m == mode
    )
    for mode in sorted(rep)
}

    return failures, mode_totals

def csv_report():

    import csv

    payments = []

    with open("data/payments.csv", "r") as file:

        reader = csv.DictReader(file)

        payments = [
            (row["payment_id"], row["amount"], row["mode"])
            for row in reader
        ]

    return generate_report(payments)


