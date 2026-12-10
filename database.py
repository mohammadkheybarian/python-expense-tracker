import sqlite3
def get_connection():
    connection = sqlite3.connect("database/expenses.db")
    connection.row_factory=sqlite3.Row
    return connection
def create_table():
    connection = get_connection()
    connection.execute("""
    CREATE TABLE IF NOT EXISTS 
transactions (
            id INTEGER PRIMARY KEY
AUTOINCREMENT,
              type TEXT NOT NULL,
              amount REAL NOT NULL,
              category TEXT NOT NULL,
              description TEXT
              )
        """)
    connection.commit()
    connection.close()
def add_transaction(type,amount,category,description):
    connection = get_connection()
    connection.execute(
        """
        INSERT INTO transactions (type,amount,category,description)
        Values(?,?,?,?)
        """,(type,amount,category,description)
    )
    connection.commit()
    connection.close()
def get_transactions():
    connection = get_connection()
    transactions = connection.execute("SELECT * FROM transactions ORDER BY id DESC").fetchall()
    connection.close()
    return transactions