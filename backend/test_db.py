import mysql.connector

try:
    db = mysql.connector.connect(
        host="localhost",
        user="root",
        password="",   # same as app.py
        database="college_website"
    )
    print("✅ MySQL Connected Successfully")
except Exception as e:
    print("❌ Error:", e)