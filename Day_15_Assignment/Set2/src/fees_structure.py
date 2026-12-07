# Approach 1 - Procedural programming

def calculate_fees_procedural(fees):

    result = []

    for fee in fees:

        if fee >= 25000:

            discount = fee * 10 / 100

            final_fee = fee - discount

        else:

            final_fee = fee

        result.append(final_fee)

    return result


# Approach 2 - Lambda and map

def calculate_fees_lambda(fees):

    return list(
        map(
            lambda fee: fee - fee * 10 / 100
            if fee >= 25000 else fee,
            fees
        )
    )


# Approach 3 - List comprehension

def calculate_fees_comprehension(fees):

    return [
        fee - fee * 10 / 100 if fee >= 25000 else fee
        for fee in fees
    ]