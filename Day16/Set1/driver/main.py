from src.payment import check_payment, reconcile_payment
from collections import Counter
from src.error_handling import (
    bare_except_example,
    swallowing_example,
    process_payment
)
from src.report import *
from src.exception import (
    PaymentError,
    ValidationError,
    ReconciliationError,
    InvalidAmountError
)


def main():

    payments = [
        ("P001", 1000, 1000),
        ("", 500, 500),
        ("P003", -200, -200),
        ("P004", 1000, 800),
        ("P005", 500, 500)
    ]

    for payment_id, expected, received in payments:

        print("\nPayment:", payment_id)

        try:

            check_payment(payment_id, received)

            reconcile_payment(expected, received)

        except InvalidAmountError as e:

            print("Invalid Amount Error:", e)

        except ValidationError as e:

            print("Validation Error:", e)

        except ReconciliationError as e:

            print("Reconciliation Error:", e)

        except PaymentError as e:

            print("Payment Error:", e)

        else:

            print("Payment processed successfully")

        finally:

            print("Processing completed")

        print(" Bare Except Example ")

    bare_except_example()

    print("\n Swallowing Exception Example")

    swallowing_example()

    print("\nCorrect Exception Handling")

    payments = [
        ("P001", "500"),
        ("P002", "abc"),
        ("P003", "-200"),
        ("P004", "1000"),
        ("P005", "0")
    ]

    for payment_id, amount in payments:

        process_payment(payment_id, amount)

        print("------------------------")

    payments = [
        ("P001", "500", "UPI"),
        ("P002", "1000", "Card"),
        ("P003", "abc", "Cash"),
        ("P004", "-200", "UPI"),
        ("P005", "1500", "UPI"),
        ("P006", "800", "Cash"),
        ("P007", "0", "Card")
    ]

    failures_s, totals = generate_report(payments)

    print("Failure Summary")

    for error, count in failures_s.items():
        print(error, ":", count)

    print("\n--- Payment Summary ---")

    for mode, amount in totals.items():
        print(mode, ":", amount)

    print("\nTotal Failures:", sum(failures_s.values()))

    print("Total Amount:", sum(totals.values()))

    # Save report into a file
    with open("data/summary.txt", "w") as file:

        file.write("Failure Summary\n")

        for error, count in failures_s.items():
            file.write(f"{error}: {count}\n")

        file.write("\nPayment Summary\n")

        for mode, amount in totals.items():
            file.write(f"{mode}: {amount}\n")

        file.write(f"\nTotal Failures: {sum(failures_s.values())}\n")
        file.write(f"Total Amount: {sum(totals.values())}\n")

if __name__ == "__main__":
    main()