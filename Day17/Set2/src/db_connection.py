import pyodbc
import os


def get_connection(autocommit=False):

    password = os.environ["DB_PASSWORD"]
    password = password.replace("}", "}}")

    conn = pyodbc.connect(
        "DRIVER={ODBC Driver 18 for SQL Server};"
        "SERVER=127.0.0.1,1433;"
        "DATABASE=BankDB;"
        "UID=sa;"
        f"PWD={{{password}}};"
        "TrustServerCertificate=yes;",
        autocommit=autocommit
    )

    return conn