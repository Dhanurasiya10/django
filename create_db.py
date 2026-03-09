import pymysql

try:
    connection = pymysql.connect(host='127.0.0.1', user='root', password='')
    cursor = connection.cursor()
    cursor.execute("CREATE DATABASE IF NOT EXISTS student_db")
    print("Database created or already exists.")
    connection.close()
except Exception as e:
    print(f"Error: {e}")
