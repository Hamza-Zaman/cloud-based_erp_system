import sqlite3

# Connect to DB
conn = sqlite3.connect('cloud_erp.db')
cursor = conn.cursor()

# Query data
cursor.execute("SELECT Customer, SUM(Quantity * Price) as TotalValue FROM orders GROUP BY Customer")
for row in cursor.fetchall():
    print(row)
