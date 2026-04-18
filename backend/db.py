import mysql.connector

def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="",   # keep empty if no password
        database="college_website"
    )

# test database connection
if __name__ == "__main__":
    conn = get_connection()
    if conn.is_connected():
        print("Database connected successfully")