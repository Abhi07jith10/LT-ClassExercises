import mysql.connector

db=mysql.connector.connect(
    host = "localhost",
    user = "root",
    password = "root",
    database = "TechMart_DB")
print("connection success")

cursor=db.cursor()
query="show tables"
cursor.execute(query)
for i in cursor.fetchall():
    print(i)


