from collections import Counter
from itertools import groupby
from statistics import mean

# 1. Revenue per category
def revenue_per_category(sales):

    categories = {
        order["category"] for order in sales
    }

    result = {
        category: sum(
            order["revenue"]
            for order in sales
            if order["category"] == category
        )
        for category in categories
    }

    return result


# 2. Top-N customers
def top_customers(sales, n):

    customers = Counter()

    for order in sales:

        customers[order["customer"]] += order["revenue"]

    return customers.most_common(n)


# 3. High and low value orders
def partition_orders(sales, limit):

    high = [
        order for order in sales
        if order["revenue"] >= limit
    ]

    low = [
        order for order in sales
        if order["revenue"] < limit
    ]

    return high, low


# 4. Month-wise sales
def monthly_sales(sales):

    sorted_sales = sorted(
        sales,
        key=lambda order: order["date"][:7]
    )

    result = {}
 
    for month, group in groupby(
        sorted_sales,
        key=lambda order: order["date"][:7]
    ):

        result[month] = sum(
            order["revenue"] for order in group
        )

    return result


# 5. Repeat customers
def repeat_customers(sales):

    counts = Counter(
        order["customer"] for order in sales
    )

    result = {
        customer: count
        for customer, count in counts.items()
        if count > 1
    }

    return result


# 6. Average basket value
def average_basket(sales):

    if not sales:
        return 0

    total = sum(
        order["revenue"] for order in sales
    )

    return total / len(sales)

# Calculate average order value
def average_using_mean(sales):

    revenues = [
        order["revenue"] for order in sales
    ]

    return mean(revenues)


# Group orders by region and city
def region_city_count(sales):

    regions = {
        order["region"] for order in sales
    }

    result = {
        region: {
            city: sum(
                1 for order in sales
                if order["region"] == region
                and order["city"] == city
            )
            for city in {
                order["city"] for order in sales
                if order["region"] == region
            }
        }
        for region in regions
    }

    return result