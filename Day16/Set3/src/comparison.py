# Method 1: Using comprehension
def using_comprehension(sales):

    return [
        order["revenue"] * 0.80
        if order["revenue"] >= 3000
        else order["revenue"] * 0.90
        if order["revenue"] >= 2000
        else order["revenue"] * 0.95
        if order["revenue"] >= 1000
        else order["revenue"]
        for order in sales
    ]


# Method 2: Using normal loop
def using_loop(sales):

    result = []

    for order in sales:

        revenue = order["revenue"]

        if revenue >= 3000:

            discount = 0.20

        elif revenue >= 2000:

            discount = 0.10

        elif revenue >= 1000:

            discount = 0.05

        else:

            discount = 0

        discount_amount = revenue * discount

        final_amount = revenue - discount_amount

        print(
            "Order:", order["order_id"],
            "Discount:", discount_amount,
            "Final Amount:", final_amount
        )

        result.append(final_amount)

    return result