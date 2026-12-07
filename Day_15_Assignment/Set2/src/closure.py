# Before fixing late binding

def create_discounts_wrong(percentages):

    functions = []

    for p in percentages:

        functions.append(
            lambda fee: fee - fee * p / 100
        )

    return functions


# After fixing late binding

def create_discounts_correct(percentages):

    functions = []

    for p in percentages:

        functions.append(
            lambda fee, p=p: fee - fee * p / 100
        )

    return functions