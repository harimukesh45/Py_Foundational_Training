from src.exception import InvalidAmountError


# Anti-pattern 1: Bare except
def bare_except_example():

    try:
        amount = float("abc")

    except:
        print("Something went wrong")


# Anti-pattern 2: Swallowing exceptions
def swallowing_example():

    try:
        amount = float("abc")

    except ValueError:
        pass

    print("Processing completed")


# Correct exception handling
def process_payment(payment_id, value):

    try:

        amount = float(value)

        if amount <= 0:
            raise InvalidAmountError(
                "Amount must be positive"
            )

    except ValueError as e:

        print(payment_id, "- ValueError:", e)

    except InvalidAmountError as e:

        print(payment_id, "- InvalidAmountError:", e)

    else:

        print(payment_id, "- Payment successful:", amount)

    finally:

        print("Processing completed")