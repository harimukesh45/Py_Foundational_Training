import threading
import time


class BankAccount:

    def __init__(self, balance):

        self.balance = balance
        self.lock = threading.Lock()


    # Withdrawal without lock
    def withdraw_without_lock(self, amount):

        current_balance = self.balance

        time.sleep(0.1)

        self.balance = current_balance - amount

        print(
            threading.current_thread().name,
            "Balance:", self.balance
        )


    # Withdrawal with lock
    def withdraw_with_lock(self, amount):

        with self.lock:

            current_balance = self.balance

            time.sleep(0.1)

            self.balance = current_balance - amount

            print(
                threading.current_thread().name,
                "Balance:", self.balance
            )