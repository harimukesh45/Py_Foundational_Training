from src.db_connection import get_connection
from decimal import Decimal


class TransferService:

    def transfer(self, from_id, to_id, amount):

        amount = Decimal(str(amount))

        if amount <= 0:
            raise ValueError("Amount must be positive")

        if from_id == to_id:
            raise ValueError("Accounts must be different")

        conn = get_connection()

        try:

            cursor = conn.cursor()

            # Step 1: Debit sender
            cursor.execute(
                """
                UPDATE Accounts
                SET Balance = Balance - ?
                WHERE AccountID = ?
                AND Balance >= ?
                """,
                (amount, from_id, amount)
            )

            if cursor.rowcount != 1:
                raise ValueError(
                    "Sender not found or insufficient balance"
                )

            print("Debit successful")

            # Step 2: Credit receiver
            cursor.execute(
                """
                UPDATE Accounts
                SET Balance = Balance + ?
                WHERE AccountID = ?
                """,
                (amount, to_id)
            )

            if cursor.rowcount != 1:
                raise ValueError("Receiver account not found")

            print("Credit successful")

            # Step 3: Commit transaction
            conn.commit()

            print("Transfer successful")
            return True

        except Exception as e:

            # Step 4: Rollback transaction
            conn.rollback()

            print("Transfer failed:", e)
            print("Transaction rolled back")

            return False

        finally:

            conn.close()


    def show_accounts(self):

        conn = get_connection()

        try:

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

        finally:

            conn.close()