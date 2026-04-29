"""Database connection helper for MSSQL via pyodbc."""

import os

import pyodbc

DB_CONFIG = {
    "driver": os.getenv("MSSQL_DRIVER", "ODBC Driver 17 for SQL Server"),
    "server": os.getenv("MSSQL_SERVER", r"localhost\SQLEXPRESS"),
    "database": os.getenv("MSSQL_DATABASE", "COSTING"),
    "user": os.getenv("MSSQL_USER", "sa"),
    "password": os.getenv("MSSQL_PASSWORD", ""),
    "trusted_connection": os.getenv("MSSQL_TRUSTED_CONNECTION", "no"),
}


def get_connection():
    """Return a new pyodbc connection using the current DB_CONFIG."""
    cfg = DB_CONFIG
    if cfg["trusted_connection"].lower() == "yes":
        conn_str = (
            f"DRIVER={{{cfg['driver']}}};"
            f"SERVER={cfg['server']};"
            f"DATABASE={cfg['database']};"
            "Trusted_Connection=yes;"
        )
    else:
        conn_str = (
            f"DRIVER={{{cfg['driver']}}};"
            f"SERVER={cfg['server']};"
            f"DATABASE={cfg['database']};"
            f"UID={cfg['user']};"
            f"PWD={cfg['password']};"
        )
    return pyodbc.connect(conn_str)


def init_db():
    """Create the ExpenseTransactions table if it does not exist."""
    ddl = """
    IF NOT EXISTS (
        SELECT * FROM INFORMATION_SCHEMA.TABLES
        WHERE TABLE_NAME = 'ExpenseTransactions'
    )
    BEGIN
        CREATE TABLE ExpenseTransactions (
            TransactionNo    INT IDENTITY(1,1) PRIMARY KEY,
            TransactionDate  DATE         NOT NULL DEFAULT GETDATE(),
            ExpenseType      VARCHAR(50)  NOT NULL,
            SpendAt          VARCHAR(50)  NOT NULL,
            Amount           DECIMAL(10,2) NOT NULL
        );
    END
    """
    conn = get_connection()
    try:
        conn.execute(ddl)
        conn.commit()
    finally:
        conn.close()
