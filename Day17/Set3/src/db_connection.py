import os
import pyodbc
from src.retry import retry, DatabaseConnectionError

def get_connection():
    password = os.getenv('DB_PASSWORD')
    if not password:
        raise DatabaseConnectionError('Set DB_PASSWORD before connecting to SQL Server')
    password = password.replace('}', '}}')
    def connect():
        return pyodbc.connect('DRIVER={ODBC Driver 18 for SQL Server};SERVER=127.0.0.1,1433;DATABASE=LearningDB;UID=sa;' + 'PWD={' + password + '};TrustServerCertificate=yes;', timeout=5)
    return retry(connect, pyodbc.OperationalError, 'SQL Server connection')
