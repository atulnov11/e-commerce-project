import pandas as pd
import mysql.connector
from mysql.connector import connection
import matplotlib.pyplot as plt
from mysql.connector import Error

try:
    # 1️⃣ CONNECT TO MYSQL
    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="B104@Kailashtower"
    )

    if conn.is_connected():
        print("✅ Database connected successfully")

except Error as e:
    print("❌ MySQL Error:", e)

finally:
    if conn is not None and conn.is_connected():
        print("🔒 MySQL connection is closed")

print("Run the query to solve the question")
print("Question - 1 - 1. List all unique cities where customers are located.")

cursor= conn.cursor()
cursor.execute("use ecommerce")
# cursor.execute("SELECT DISTINCT customer_city FROM customers")
cursor.execute("SELECT * from customers LIMIT 10")
result = cursor.fetchall()
for row in result:
    print(row)

print("-------------------------------")

print("Question -2 - Count the number of orders placed in 2017")

cursor= conn.cursor()
cursor.execute("SELECT count(order_id) from orders where year(order_purchase_timestamp)=2017")
result = cursor.fetchall()
for row in result:
    print(row)


print("-------------------------------")
print("Question -3 - 3. Find the total sales per category.")

cursor= conn.cursor()
cursor.execute("select products.product_category, sum(payments.payment_value) from order_items inner join payments on payments.order_id=order_items.order_id inner join products on products.product_id=order_items.product_id group by products.product_category")
result = cursor.fetchall()
for row in result:
    print(row)


print("-------------------------------")
print("Question  4. Calculate the percentage of orders that were paid in installments.")
cursor= conn.cursor()
cursor.execute(" select sum(case when payment_installments >=1 then 1 else 0 end)/count(*)*100 as payment_ratio from payments")
result = cursor.fetchall()
for row in result:
    print(row) 
cursor.close()