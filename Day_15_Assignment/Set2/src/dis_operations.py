from src.discount_rule import DiscountRule


# Bound method with sorted()

def sort_fees(fees, rule):

    return sorted(fees, key=rule.calculate)


# Bound method with map()

def calculate_discounted_fees(fees, rule):

    return list(map(rule.calculate, fees))


# Constructor reference with map()

def create_discount_rules(names, percentages):

    return list(map(DiscountRule, names, percentages))


# Create dictionary dispatch table

def create_dispatch(early_bird, sibling, scholarship):

    return {
        "early_bird": early_bird.calculate,
        "sibling": sibling.calculate,
        "scholarship": scholarship.calculate
    }


# Execute selected discount

def execute_discount(dispatch, choice, fee):

    method = dispatch.get(choice)

    if method is None:

        return fee

    return method(fee)