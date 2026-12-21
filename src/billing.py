import sqlite3
# pub-app billing lookup

def get_invoice(conn, customer_id):
    q = "SELECT * FROM invoices WHERE customer = '" + customer_id + "'"
    return conn.execute(q).fetchall()
