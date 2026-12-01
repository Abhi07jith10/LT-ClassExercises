# - - - - -Blood Donor Management CRUD Application- - - - -

# Develop a Python Console Application to manage a Blood Donor
# Management System using Object-Oriented Programming (OOP) and MySQL.
# Database Details
#     Database    : blooddb
#     Table       : donor
# Columns:
#     id          — INT, Primary Key, Auto Increment
#     name        — VARCHAR(100)
#     bloodgroup — VARCHAR(5)
#     phone       — VARCHAR(15)
#     city        — VARCHAR(100)
#     last_donation — DATE  "yyyy-mm-dd"

import mysql.connector

class Blood_donor():
    def __init__(self):
        self.db=mysql.connector.connect(
            host="localhost",
            user="root",
            password="root",
            database="blooddb"
        )

        print("connection succesfull")

        self.cursor=self.db.cursor()

    def get(self):
        query="select * from donor"
        self.cursor.execute(query)
        print(self.cursor.fetchall())

    
    def post(self,name,bloodgroup,phone,city,last_donation):
        query="insert into donor(name,bloodgroup,phone,city,last_donation)values(%s,%s,%s,%s,%s);"
        values=(name,bloodgroup,phone,city,last_donation)  #tuple
        self.cursor.execute(query,values)

        self.db.commit()
        print("completed") 

    def retrieve(self,id):
        query="select * from donor where id=%s"
        value=(id,)
        self.cursor.execute(query,value)
        print(self.cursor.fetchone())

    def delete(self,id):
        
            query = "delete from donor where id=%s"
            value=(id,)
            self.cursor.execute(query,value)
            # print(self.cursor.fetchone())
            self.db.commit()
            print("delete succesfull")

    
        

        


    
obj1=Blood_donor()
obj1.post(name="Abhi",bloodgroup="O+",phone="6282489076",city="tvm",last_donation="2020-12-10")
obj1.get()
obj1.retrieve(1)
obj1.delete(1)
