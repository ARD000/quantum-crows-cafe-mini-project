import psycopg2

def get_connection():
    conn = psycopg2.connect(
        host="192.168.0.25",
        port=5432,
        database="coffee_shop",
        user="postgres",
        password="mysecretpassword"
    )
    return conn

# if __name__ == "__main__":
#     try:
#         conn = get_connection()
#         print("Connection successful!")
#         conn.close()
#     except Exception as e:
#         print(f"Connection failed: {e}")