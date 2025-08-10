import pandas as pd
import sqlite3

# Load CSV
df = pd.read_csv('data/erp_orders.csv')

# Connect to cloud-simulated DB (SQLite for demo)
conn = sqlite3.connect('cloud_erp.db')

# Save data
df.to_sql('orders', conn, if_exists='replace', index=False)

print("Data loaded to cloud ERP database successfully!")
