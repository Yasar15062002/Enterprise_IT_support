import sqlite3

conn = sqlite3.connect("data/support.db")

cursor = conn.cursor()

cursor.execute("SELECT * FROM tickets")

rows = cursor.fetchall()

for row in rows:
    print(row)

conn.close()