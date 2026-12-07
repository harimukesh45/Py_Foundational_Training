from concurrent.futures import ThreadPoolExecutor
from src.db_connection import get_connection
import threading
import pyodbc


class ConcurrentOrders:

    def place_order(self, customer_id):

        customer_name = f"Customer_{customer_id}"
        product_id = 101
        quantity = 1

        thread_name = threading.current_thread().name

        try:

            with get_connection() as conn:

                cursor = conn.cursor()

                cursor.execute(
                    "{CALL usp_PlaceOrder (?, ?, ?)}",
                    (customer_name, product_id, quantity)
                )

            print(f"{thread_name} - {customer_name}: SUCCESS")

            return True

        except pyodbc.Error as e:

            print(f"{thread_name} - {customer_name}: FAILED")
            print("Reason:", e)

            return False


    def run_concurrent_orders(self):

        customer_ids = range(1, 21)

        with ThreadPoolExecutor(max_workers=5) as executor:

            results = list(
                executor.map(self.place_order, customer_ids)
            )

        successful = results.count(True)
        failed = results.count(False)

        print("\n----- ORDER SUMMARY -----")
        print("Total orders:", len(results))
        print("Successful orders:", successful)
        print("Failed orders:", failed)