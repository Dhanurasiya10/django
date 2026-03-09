import pymysql

passwords = ['', 'root', 'admin', 'password']
success = False

for pw in passwords:
    try:
        connection = pymysql.connect(host='127.0.0.1', user='root', password=pw)
        cursor = connection.cursor()
        cursor.execute("CREATE DATABASE IF NOT EXISTS student_db")
        print(f"SUCCESS: Connected with password '{pw}'")
        connection.close()
        success = True
        break
    except Exception as e:
        print(f"Failed with password '{pw}': {e}")

if not success:
    print("CRITICAL_FAILURE: Could not connect to MySQL with common credentials.")
