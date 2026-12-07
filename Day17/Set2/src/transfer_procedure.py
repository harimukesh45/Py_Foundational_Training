import pyodbc
from src.db_connection import get_connection


class TransferProcedure:

    def transfer(self, from_id, to_id, amount):

        conn = None
        cursor = None

        try:

            conn = get_connection(autocommit=True)

            cursor = conn.cursor()

            query = """
                SET NOCOUNT ON;

                DECLARE @Result VARCHAR(200);

                EXEC usp_TransferMoney
                    @FromID = ?,
                    @ToID = ?,
                    @Amount = ?,
                    @Status = @Result OUTPUT;

                SELECT @Result AS Status;
            """

            cursor.execute(
                query,
                (from_id, to_id, amount)
            )

            result = "No status returned"

            # Process all result sets
            while True:

                if cursor.description is not None:

                    rows = cursor.fetchall()

                    if cursor.description[0][0] == "Status" and rows:
                        result = rows[0][0]

                if not cursor.nextset():
                    break

            return result

        except pyodbc.Error as e:

            return f"Database error: {e}"

        finally:

            if cursor is not None:
                cursor.close()

            if conn is not None:
                conn.close()


    def show_accounts(self):

        conn = None
        cursor = None

        try:

            conn = get_connection(autocommit=True)

            cursor = conn.cursor()

            cursor.execute(
                "SELECT * FROM Accounts ORDER BY AccountID"
            )

            rows = cursor.fetchall()

            for row in rows:

                print(
                    row.AccountID,
                    row.CustomerName,
                    row.Balance
                )

        except pyodbc.Error as e:

            print(f"Database error: {e}")

        finally:

            if cursor is not None:
                cursor.close()

            if conn is not None:
                conn.close()