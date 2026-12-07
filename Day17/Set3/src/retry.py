import time

class DatabaseConnectionError(Exception):
    pass

def retry(operation, errors, label, attempts=3):
    for attempt in range(1, attempts + 1):
        try:
            return operation()
        except errors:
            if attempt == attempts:
                raise DatabaseConnectionError(f'{label} failed after {attempts} attempts') from None
            print(f'{label}: retry {attempt}/{attempts-1}')
            time.sleep(attempt)
