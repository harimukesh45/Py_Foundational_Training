from functools import reduce

from src.order import Order


def get_amounts(orders):

    return list(map(lambda o: o.amount, orders))


def total_payable(orders):

    amounts = get_amounts(orders)

    return reduce(lambda a, b: a + b, amounts, 0)


def highest_order_value(orders):

    amounts = get_amounts(orders)

    return reduce(
        lambda a, b: a if a > b else b,
        amounts,
        0
    )

def find_orders_by_orderid(orders:list[Order],order_id:int) -> Order | None:
    if not orders:
        return None
    for order in orders:
        if order.order_id == order_id:
            return order

    return None