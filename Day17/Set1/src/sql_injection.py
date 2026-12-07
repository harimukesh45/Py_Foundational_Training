from src.db_connection import get_connection


class SQLInjectionDemo:

    # Unsafe query
    def unsafe_search(self, customer_name):

        with get_connection() as conn:

            cursor = conn.cursor()

            query = f"""
                SELECT * FROM Orders
                WHERE CustomerName = '{customer_name}'
            """

            print("Generated query:", query)

            cursor.execute(query)

            return cursor.fetchall()


    # Safe query
    def safe_search(self, customer_name):

        with get_connection() as conn:

            cursor = conn.cursor()

            query = """
                SELECT * FROM Orders
                WHERE CustomerName = ?
            """

            print("Query:", query)
            print("Parameter:", customer_name)

            cursor.execute(query, (customer_name,))

            return cursor.fetchall()