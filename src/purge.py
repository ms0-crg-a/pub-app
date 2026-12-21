def purge(conn, account):
    return conn.execute("DELETE FROM accounts WHERE name = " % account)
