from src.order import Order
from src.validation import *
from src.rules import and_, or_, negate
from src.orderservice import *
from src.taxes import *


def main():

    order1 = Order(101, 1500, "600001", 5, False, "UPI")

    print("Order ID:", order1.order_id)

    print("Amount Valid:", validate_amount(order1))
    print("Pincode Valid:", validate_pin(order1))
    print("Stock Available:", stock_validation(order1))
    print("Coupon Valid:", valid_coupon(order1))
    print("Payment Valid:", valid_payment(order1))

    orders = [
        Order(101, 1500, "600001", 5, False, "UPI"),
        Order(102, -500, "600002", 3, False, "Card"),
        Order(103, 2000, "123", 4, False, "COD"),
        Order(104, 3000, "600004", 0, False, "UPI"),
        Order(105, 1200, "600005", 2, True, "Card"),
        Order(106, 1800, "600006", 5, False, "Cheque"),
        Order(107, 2500, "600007", 8, False, "UPI"),
        Order(108, 4000, "600008", 6, False, "Card"),
        Order(109, 0, "600009", 0, True, "Cheque"),
        Order(110, 5000, "600010", 9, False, "COD")
    ]

    # Combine all five validation rules

    all_rules = and_(
        validate_amount,
        validate_pin,
        stock_validation,
        valid_coupon,
        valid_payment
    )

    # AND operation

    valid_orders = list(filter(all_rules, orders))

    print("Valid Orders:")

    for order in valid_orders:
        print(order.order_id, order.amount)


    # OR operation

    either_rule = or_(validate_amount, stock_validation)

    either_orders = list(filter(either_rule, orders))

    print("\nOrders with valid amount OR stock:")

    for order in either_orders:
        print(order.order_id)


    # NEGATE operation

    invalid_orders = list(filter(negate(all_rules), orders))

    print("\nInvalid Orders:")

    for order in invalid_orders:
        print(order.order_id)


    # Find out-of-stock orders

    out_of_stock = list(
        filter(negate(stock_validation), orders)
    )

    print("\nOut of Stock Orders:")

    for order in out_of_stock:
        print(order.order_id)

        # Task 3 - Map and Reduce

    print("\n----- Task 3 -----")

    amounts = get_amounts(valid_orders)

    print("Order Amounts:", amounts)

    total = total_payable(valid_orders)

    print("Total Payable:", total)

    highest = highest_order_value(valid_orders)

    print("Highest Order Value:", highest)

    # Task 4 - Tax Calculation
    amount = total_payable(valid_orders)

    print(f"\n order amount:{amount})")

    print("Tax Calculation for TN:",tn_tax(amount))
    print("Tax Calculation for KL:",kerala_tax(amount))
    print("Tax Calculation for KA:",karnataka_tax(amount))

        # Task 5 - None handling

    print("\n----- Task 5 -----")

    search_id = int(input("Enter Order ID: "))

    if (order := find_orders_by_orderid(orders, search_id)) is not None:

        print("Order Found")
        print("Order ID:", order.order_id)
        print("Amount:", order.amount)
        print("Pincode:", order.pincode)
        print("Stock:", order.stock)
        print("Payment Mode:", order.payment_mode)

    else:

        print("Order not found")

if __name__ == "__main__":
    main()
