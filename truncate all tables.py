import mysql.connector

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="B104@Kailashtower",
    database="ecommerce"
)

cursor = conn.cursor()

cursor.execute("SET FOREIGN_KEY_CHECKS = 0")

cursor.execute("""
SELECT table_name
FROM information_schema.tables
WHERE table_schema = 'ecommerce'
""")

tables = cursor.fetchall()

for (table,) in tables:
    print(f"🧹 Truncating {table}")
    cursor.execute(f"TRUNCATE TABLE {table}")

cursor.execute("SET FOREIGN_KEY_CHECKS = 1")

conn.commit()
cursor.close()
conn.close()

print("✅ All tables emptied successfully")
