from src.discount_rule import *
from src.discountservice import *
from src.fees_structure import *
from src.dis_operations import *
from src.closure import *

def main():

    fee = 50000

    # Create three discount objects

    early_bird = DiscountRule("Early-bird", 10)

    sibling = DiscountRule("Sibling", 5)

    scholarship = DiscountRule("Scholarship", 20)


    print("Original Fee:", fee)

    print("\n----- Discount Calculation -----")

    print(early_bird.name, "Final Fee:", early_bird(fee))

    print(sibling.name, "Final Fee:", sibling(fee))

    print(scholarship.name, "Final Fee:", scholarship(fee))

        # Task 2 - Chain discounts

    print("\n----- Task 2 -----")

    discounts = [
        early_bird,
        sibling,
        scholarship
    ]

    final_fee = apply_discounts(fee, discounts)

    print("Original Fee:", fee)

    print("Final Fee:", final_fee)

    print("Total Savings:", fee - final_fee)

    print("---Task 3------")
        # Task 3

    print("\n----- Task 3 -----")

    fees = [10000, 25000, 50000, 15000, 30000]

    procedural_result = calculate_fees_procedural(fees)

    lambda_result = calculate_fees_lambda(fees)

    comprehension_result = calculate_fees_comprehension(fees)

    print("Original Fees:", fees)

    print("Procedural Result:", procedural_result)

    print("Lambda Result:", lambda_result)

    print("Comprehension Result:", comprehension_result)

        # Task 4

    print("\n----- Task 4 -----")

    fee = 50000

    fees = [50000, 10000, 30000, 25000]

    # 1. Bound method with sorted()

    print("\n----- Sorted Fees -----")

    sorted_fees = sort_fees(fees, early_bird)

    print("Original Fees:", fees)

    print("Sorted Fees:", sorted_fees)


    # 2. Bound method with map()

    print("\n----- Discounted Fees -----")

    discounted_fees = calculate_discounted_fees(
        fees, early_bird
    )

    print(discounted_fees)


    # 3. Constructor reference with map()

    print("\n----- Create Discount Objects -----")

    names = ["Early-bird", "Sibling", "Scholarship"]

    percentages = [10, 5, 20]

    new_rules = create_discount_rules(
        names, percentages
    )

    for rule in new_rules:

        print(rule.name, rule.percentage)


    # 4. Dictionary dispatch table

    print("\n----- Dictionary Dispatch -----")

    dispatch = create_dispatch(
        early_bird, sibling, scholarship
    )

    print(
        "Early-bird:",
        execute_discount(dispatch, "early_bird", fee)
    )

    print(
        "Sibling:",
        execute_discount(dispatch, "sibling", fee)
    )

    print(
        "Scholarship:",
        execute_discount(dispatch, "scholarship", fee)
    )

    print(
        "Invalid Discount:",
        execute_discount(dispatch, "sports", fee)
    )

    print("\n----- Task 5 -----")

    fee = 50000

    percentages = [10, 5, 20]

    wrong = create_discounts_wrong(percentages)

    correct = create_discounts_correct(percentages)

    print("Before Fixing:")

    for func in wrong:
        print(func(fee))

    print("After Fixing:")

    for func in correct:
        print(func(fee))
if __name__ == "__main__":
    main()