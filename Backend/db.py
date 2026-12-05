import mysql.connector

def get_connection():
    conn = mysql.connector.connect(
        host="127.0.0.1",
        user="root",
        password="bhushan2005",
        database="stock_flow",
        port=3306
    )

    return conn


conn = get_connection()

if conn.is_connected():
    print("MySQL connected successfully!")

conn.close()