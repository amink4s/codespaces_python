import mysql.connector

try:
    connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password="1234",
        database="test"
    )

    if connection.is_connected():
        print("Successfully connected to MySQL database!")
        cursor = connection.cursor()
        cursor.execute("SELECT VERSION()")
        db_version = cursor.fetchone()
        print("Database version:", db_version[0])

except mysql.connector.Error as e:
    print(f"Error connecting to MySQL: {e}")

finally:
    if 'connection' in locals() and connection.is_connected():
        cursor.close()
        connection.close()
        print("MySQL connection is closed.")