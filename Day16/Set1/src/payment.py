import csv

from src.audit import AuditLog

from src.exception import (
    PaymentError,
    ValidationError,
    ReconciliationError,
    InvalidAmountError
)


# Task 1: Generate CSV file
def generate_csv():

    with open("data/payments.csv", "w", newline="") as file:

        writer = csv.writer(file)

        writer.writerow(["payment_id", "amount", "mode"])

        for i in range(1, 201):

            amount = i * 100
            mode = "UPI"

            if i == 3:
                amount = "abc"

            elif i == 4:
                amount = -300

            elif i == 6:
                amount = 0

            writer.writerow([f"P{i:03}", amount, mode])


# Task 1: Validate CSV records
def validate_payment(row):

    payment_id = row["payment_id"]
    mode = row["mode"]

    try:
        amount = float(row["amount"])

    except ValueError as e:
        raise InvalidAmountError(
            "Amount is not a valid number"
        ) from e

    if amount <= 0:
        raise InvalidAmountError(
            "Amount must be positive"
        )

    return payment_id, amount, mode


# Task 2: Read payments and maintain audit log
def read_payments():

    with AuditLog("data/audit.txt") as log:

        with open("data/payments.csv", "r") as file:

            reader = csv.DictReader(file)

            for row in reader:

                try:
                    payment_id, amount, mode = validate_payment(row)

                except (ValueError, KeyError, PaymentError) as e:

                    message = f"{row.get('payment_id')} : {e}"

                    log.write(message + "\n")

                    print(message)

                else:
                    print(payment_id, amount, mode, "- Success")


# Task 3: Check payment details
def check_payment(payment_id, amount):

    if payment_id == "":
        raise ValidationError("Payment ID is missing")

    if amount <= 0:
        raise InvalidAmountError("Amount must be positive")

    print("Payment validation successful")


# Task 3: Reconcile payment
def reconcile_payment(expected, received):

    if expected != received:
        raise ReconciliationError(
            "Expected and received amounts do not match"
        )

    print("Reconciliation successful")