import mysql.connector
from mysql.connector import Error

conn = None
cursor = None

try:
    # 1️⃣ CONNECT TO MYSQL
    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="B104@Kailashtower"
    )

    if conn.is_connected():
        print("✅ Database connected successfully")

    cursor = conn.cursor()

    # 2️⃣ CREATE DATABASE
    cursor.execute("CREATE DATABASE IF NOT EXISTS ecommerce")
    cursor.execute("USE ecommerce")
    print("✅ Using ecommerce database")

    # 3️⃣ CREATE TABLE: PRODUCTS
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS products (
        product_id VARCHAR(50) PRIMARY KEY,
        product_category VARCHAR(100),
        product_name_length INT,
        product_description_length INT,
        product_photos_qty INT,
        product_weight_g INT,
        product_length_cm INT,
        product_height_cm INT,
        product_width_cm INT
    )
    """)

    # 4️⃣ CREATE TABLE: SELLERS
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS sellers (
        seller_id VARCHAR(50) PRIMARY KEY,
        seller_zip_code_prefix INT,
        seller_city VARCHAR(50),
        seller_state CHAR(2)
    )
    """)

    # 5️⃣ CREATE TABLE: PAYMENTS
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS payments (
        order_id VARCHAR(50),
        payment_sequential INT,
        payment_type VARCHAR(20),
        payment_installments INT,
        PRIMARY KEY (order_id, payment_sequential)
    )
    """)

    # 6️⃣ CREATE TABLE: ORDERS
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS orders (
        order_id VARCHAR(50) PRIMARY KEY,
        customer_id VARCHAR(50) NOT NULL,
        order_status VARCHAR(30),
        order_purchase_timestamp DATETIME,
        order_approved_at DATETIME,
        order_delivered_carrier_date DATETIME,
        order_delivered_customer_date DATETIME,
        order_estimated_delivery_date DATETIME
    )
    """)

    # 7️⃣ CREATE TABLE: ORDER ITEMS
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS order_items (
        order_id VARCHAR(50),
        order_item_id INT,
        product_id VARCHAR(50),
        seller_id VARCHAR(50),
        shipping_limit_date DATETIME,
        price DECIMAL(10,2),
        freight_value DECIMAL(10,2),
        PRIMARY KEY (order_id, order_item_id)
    )
    """)

    # 8️⃣ CREATE TABLE: GEOLOCATION
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS geolocation (
        geolocation_zip_code_prefix INT,
        geolocation_lat DECIMAL(10,8),
        geolocation_lng DECIMAL(11,8),
        geolocation_city VARCHAR(100),
        geolocation_state CHAR(2)
    )
    """)

    # 9️⃣ CREATE TABLE: CUSTOMERS
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS customers (
        customer_id VARCHAR(50) PRIMARY KEY,
        customer_unique_id VARCHAR(50),
        customer_zip_code_prefix INT,
        customer_city VARCHAR(100),
        customer_state CHAR(2)
    )
    """)

    # 🔟 COMMIT CHANGES
    conn.commit()
    print("✅ All tables created successfully")

except Error as e:
    print("❌ MySQL Error:", e)

finally:
    # SAFELY CLOSE RESOURCES
    if cursor is not None:
        cursor.close()

    if conn is not None and conn.is_connected():
        conn.close()
        print("🔒 MySQL connection closed")
