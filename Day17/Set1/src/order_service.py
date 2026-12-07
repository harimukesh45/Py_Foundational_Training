from src.db_connection import get_connection
import pyodbc


class OrderService:

    def place_order(self, customer_name, product_id, quantity):

        try:

            with get_connection() as conn:

                cursor = conn.cursor()

                cursor.execute(
                    "{CALL usp_PlaceOrder (?, ?, ?)}",
                    (customer_name, product_id, quantity)
                )

            print("Order placed successfully!")
            return True

        except pyodbc.Error as e:

            print("Order failed:", e)
            return False


    def get_stock(self, product_id):

        with get_connection() as conn:

            cursor = conn.cursor()

            cursor.execute(
                "SELECT Stock FROM Products WHERE ProductID = ?",
                (product_id,)
            )

            row = cursor.fetchone()

            return row[0] if row else None