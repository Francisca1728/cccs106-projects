import mysql.connector

def connect_db():
    try:
        return mysql.connector.connect(
            host="localhost",
            user="root",
            password="admin123", 
            database="fletapp"
        )
    except mysql.connector.Error as err:
        print("Database connection failed:", err)
        return None