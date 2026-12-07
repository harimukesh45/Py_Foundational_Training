from src.concurrent_orders import ConcurrentOrders
from src.order_summary import OrderSummary
from src.sql_injection import SQLInjectionDemo
from src.order_service import OrderService
from src.order_dao import OrderDAO


def main():

    dao = OrderDAO()

    # CREATE
    print("----- CREATE ORDERS -----")

    id1 = dao.create("Arun", 101, 2)
    id2 = dao.create("Kumar", 102, 5)
    id3 = dao.create("Priya", 103, 3)
    id4 = dao.create("Ravi", 102, 9)

    print("Order created:", id1)
    print("Order created:", id2)
    print("Order created:", id3)
    print("Order created:", id4)

    # READ
    print("\n----- GET ORDER BY ID -----")

    print(dao.get_by_id(id1))

    # UPDATE
    print("\n----- UPDATE ORDER -----")

    dao.update_status(id1, "Completed")

    print("Order updated successfully")

    # LIST
    print("\n----- ALL ORDERS -----")

    for order in dao.list():
        print(order)

    # DELETE
    print("\n----- DELETE ORDER -----")

    dao.delete(id2)

    print("Order deleted:", id2)

    # FINAL RECORDS
    print("\n----- REMAINING ORDERS -----")

    for order in dao.list():
        print(order)

    
    service = OrderService()

    # Test Case 1: Successful order
    print("----- SUCCESSFUL ORDER -----")

    print("Stock before:", service.get_stock(101))

    service.place_order("Arun", 101, 5)

    print("Stock after:", service.get_stock(101))


    # Test Case 2: Insufficient stock
    print("\n----- FAILED ORDER -----")

    print("Stock before:", service.get_stock(101))

    service.place_order("Kumar", 101, 1000)

    print("Stock after:", service.get_stock(101))


    # Test Case 3: Invalid product
    print("\n----- INVALID PRODUCT -----")

    service.place_order("Ravi", 999, 2)

    demo = SQLInjectionDemo()

    normal_input = "Arun"

    injection_input = "' OR '1'='1"


    # Test Case 1
    print("----- UNSAFE QUERY: NORMAL INPUT -----")

    orders = demo.unsafe_search(normal_input)

    for order in orders:
        print(order)

    print("Total records:", len(orders))


    # Test Case 2
    print("\n----- UNSAFE QUERY: SQL INJECTION -----")

    orders = demo.unsafe_search(injection_input)

    for order in orders:
        print(order)

    print("Total records:", len(orders))


    # Test Case 3
    print("\n----- SAFE QUERY: NORMAL INPUT -----")

    orders = demo.safe_search(normal_input)

    for order in orders:
        print(order)

    print("Total records:", len(orders))


    # Test Case 4
    print("\n----- SAFE QUERY: SQL INJECTION -----")

    orders = demo.safe_search(injection_input)

    for order in orders:
        print(order)

    print("Total records:", len(orders))

    if not orders:
        print("No matching records. SQL injection prevented.")

    summary = OrderSummary()

    # Test Case 1: fetchone()
    print("----- FETCH ONE -----")

    row = summary.fetch_one()

    print(row)


    # Test Case 2: fetchmany()
    print("\n----- FETCH MANY -----")

    rows = summary.fetch_many(3)

    for row in rows:
        print(row)

    print("Total records:", len(rows))


    # Test Case 3: fetchall()
    print("\n----- FETCH ALL -----")

    rows = summary.fetch_all()

    for row in rows:
        print(row)

    print("Total records:", len(rows))


    orders = ConcurrentOrders()
    service = OrderService()

    print("----- BEFORE ORDER PLACEMENT -----")

    print("Available stock:", service.get_stock(101))

    print("\n----- CONCURRENT ORDERS -----")

    orders.run_concurrent_orders()

    print("\n----- AFTER ORDER PLACEMENT -----")

    print("Remaining stock:", service.get_stock(101))




if __name__ == "__main__":
    main()