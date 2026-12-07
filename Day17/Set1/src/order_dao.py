from src.db_connection import get_connection


class OrderDAO:

    def create(self, customer_name, product_id, quantity):

        with get_connection() as conn:

            cursor = conn.cursor()

            query = """
                INSERT INTO Orders
                (CustomerName, ProductID, Quantity)
                OUTPUT INSERTED.OrderID
                VALUES (?, ?, ?)
            """

            cursor.execute(
                query,
                (customer_name, product_id, quantity)
            )

            return cursor.fetchone()[0]


    def get_by_id(self, order_id):

        with get_connection() as conn:

            cursor = conn.cursor()

            query = """
                SELECT * FROM Orders
                WHERE OrderID = ?
            """

            cursor.execute(query, (order_id,))

            return cursor.fetchone()


    def update_status(self, order_id, status):

        with get_connection() as conn:

            cursor = conn.cursor()

            query = """
                UPDATE Orders
                SET Status = ?
                WHERE OrderID = ?
            """

            cursor.execute(query, (status, order_id))

            return cursor.rowcount


    def delete(self, order_id):

        with get_connection() as conn:

            cursor = conn.cursor()

            query = """
                DELETE FROM Orders
                WHERE OrderID = ?
            """

            cursor.execute(query, (order_id,))

            return cursor.rowcount


    def list(self):

        with get_connection() as conn:

            cursor = conn.cursor()

            cursor.execute(
                "SELECT * FROM Orders ORDER BY OrderID"
            )

            return cursor.fetchall()