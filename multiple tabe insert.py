import os
import pandas as pd
import mysql.connector
from mysql.connector import Error
import numpy as np

# -------------------------------
# CONFIG
# -------------------------------
folder_path = r"C:\data"

db_config = {
    "host": "localhost",
    "user": "root",
    "password": "B104@Kailashtower",
    "database": "ecommerce",
    "auth_plugin": "mysql_native_password"
}

# -------------------------------
# SAFE DATETIME CONVERTER
# -------------------------------
def auto_convert_datetime_columns(df, threshold=0.9):
    for col in df.columns:
        if df[col].dtype == "object":

            # Skip columns that clearly are not dates
            sample = df[col].dropna().astype(str).head(20)
            if not sample.str.contains(r"\d").any():
                continue

            parsed = pd.to_datetime(
                df[col],
                errors="coerce",
                dayfirst=True
            )

            non_null = df[col].notna().sum()
            valid = parsed.notna().sum()

            if non_null > 0 and (valid / non_null) >= threshold:
                print(f"🕒 Converting to DATETIME → {col}")
                df[col] = parsed.dt.strftime("%Y-%m-%d %H:%M:%S")

    return df

# -------------------------------
# PIPELINE START
# -------------------------------
try:
    conn = mysql.connector.connect(**db_config)
    cursor = conn.cursor()
    print("✅ Database connected")

    for file in os.listdir(folder_path):
        file_path = os.path.join(folder_path, file)

        if os.path.isdir(file_path) or file.startswith("~$"):
            continue

        table_name = os.path.splitext(file)[0]
        print(f"\n📄 Processing: {file} → {table_name}")

        # -------------------------------
        # READ FILE
        # -------------------------------
        if file.endswith(".csv"):
            df = pd.read_csv(file_path)
        elif file.endswith((".xls", ".xlsx")):
            df = pd.read_excel(file_path)
        else:
            print("⏭ Unsupported file type")
            continue

        # -------------------------------
        # 🔥 PERMANENT COLUMN SANITIZATION
        # -------------------------------
        df.columns = (
            df.columns
            .astype(str)
            .str.strip()
        )

        # Drop invalid / unnamed columns forever
        df = df.loc[:, ~df.columns.str.match(r"^(nan|none|unnamed)", case=False)]
        df = df.loc[:, df.columns != ""]

        if df.empty:
            print("⚠ No valid columns found, skipping file")
            continue

        # -------------------------------
        # DATETIME CONVERSION
        # -------------------------------
        df = auto_convert_datetime_columns(df)

        # -------------------------------
        # NaN → NULL
        # -------------------------------
        df = df.replace({np.nan: None})

        # -------------------------------
        # MATCH MYSQL TABLE COLUMNS (SCHEMA SAFE)
        # -------------------------------
        cursor.execute(f"DESCRIBE `{table_name}`")
        table_columns = {row[0] for row in cursor.fetchall()}

        df = df[[col for col in df.columns if col in table_columns]]

        if df.empty:
            print("⚠ No matching columns with table schema, skipping")
            continue

        print("🧾 Final columns:", df.columns.tolist())

        # -------------------------------
        # BUILD INSERT QUERY
        # -------------------------------
        columns_sql = ", ".join(f"`{col}`" for col in df.columns)
        placeholders = ", ".join(["%s"] * len(df.columns))

        insert_query = f"""
            INSERT INTO `{table_name}` ({columns_sql})
            VALUES ({placeholders})
        """

        data = [tuple(row) for row in df.to_numpy()]
        cursor.executemany(insert_query, data)
        conn.commit()

        print(f"✅ Inserted {cursor.rowcount} rows into {table_name}")

except Error as e:
    print("❌ MySQL Error:", e)

finally:
    if cursor:
        cursor.close()
    if conn and conn.is_connected():
        conn.close()
        print("\n✅ MySQL connection closed")
