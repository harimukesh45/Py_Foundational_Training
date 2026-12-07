from src.db_connection import get_connection


class OrderSummary:

    # Fetch one record
    def fetch_one(self):

        with get_connection() as conn:

            cursor = conn.cursor()

            cursor.execute(
                "SELECT * FROM vw_order_summary ORDER BY OrderID"
            )

            return cursor.fetchone()


    # Fetch multiple records
    def fetch_many(self, size):

        with get_connection() as conn:

            cursor = conn.cursor()

            cursor.execute(
                "SELECT * FROM vw_order_summary ORDER BY OrderID"
            )

            return cursor.fetchmany(size)


    # Fetch all records
    def fetch_all(self):

        with get_connection() as conn:

            cursor = conn.cursor()

            cursor.execute(
                "SELECT * FROM vw_order_summary ORDER BY OrderID"
            )

            return cursor.fetchall()