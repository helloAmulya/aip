# top(sql, n, params=()): return at most n rows from a query
# 1. check that n is a positive whole number
# 2. open the database
# 3. run sql with params (never build SQL with f-strings)
# 4. fetch n rows
# 5. on sqlite3.Error, say what failed and raise it again
# 6. close the connection, even if something failed


import sqlite3

conn = sqlite3.connect(":memory:")  # temporary database, end with the script

conn.execute("CREATE TABLE notes (id INTEGER, text TEXT)")
conn.execute("INSERT INTO notes VALUES (1, 'hello') , (2, 'namaste'), (3,'test') ")


def top(conn, sql, n, params=()):
    cursor = conn.execute(sql, params)
    return cursor.fetchmany(n)


# print(top(conn, "SELECT * FROM notes", 2))
# print(top(conn, "SELECT * FROM notes", 10))

print(top(conn, "SELECT * FROM notes WHERE id = ?", 10, (3,)))


conn.close()
