import os
import pyodbc
from contextlib import contextmanager


@contextmanager
def get_connection():

    password = os.environ["DB_PASSWORD"]
    password = "{" + password.replace("}", "}}") + "}"

    conn = pyodbc.connect(
        "DRIVER={ODBC Driver 18 for SQL Server};"
        "SERVER=127.0.0.1,1433;"
        "DATABASE=OrderDB;"
        "UID=sa;"
        f"PWD={password};"
        "Encrypt=yes;"
        "TrustServerCertificate=yes;",
        timeout=10
    )

    try:
        yield conn
        conn.commit()

    except Exception:
        conn.rollback()
        raise

    finally:
        conn.close()