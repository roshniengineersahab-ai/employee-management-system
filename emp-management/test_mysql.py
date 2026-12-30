# import mysql.connector

# print("Connecting to MySQL...")

# try:
#     con = mysql.connector.connect(
#         host="localhost",
#         user="root",
#         password="admin123",
#         connection_timeout=5
#     )

#     print("MYSQL CONNECTED SUCCESSFULLY!")

#     con.close()

# except Exception as e:
#     print("CONNECTION ERROR:", e)

import mysql.connector

print("Connecting to MySQL...", flush=True)

try:
    con = mysql.connector.connect(
        host="127.0.0.1",
        port=3306,
        user="root",
        password="admin123",
        connection_timeout=5,
        use_pure=True
    )

    print("MYSQL CONNECTED SUCCESSFULLY!")

    con.close()

except Exception as e:
    print("CONNECTION ERROR:", repr(e))