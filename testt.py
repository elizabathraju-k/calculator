# import mysql.connector
# mydb=mysql.connector.connect(
#     host="localhost",
#     user="root",
#     password="root",
#     db="mydatabase"
# )
# mycursor=mydb.cursor()
# # mycursor.execute("CREATE DATABASE mydatabase")
# # print("Database 'mydatabase' created successfully.")
# mycursor.execute("SHOW DATABASES")
# print("Available Databases:")
# for db in mycursor:
#     print(db)
# # mycursor.execute("CREATE TABLE customers (name VARCHAR(30), address VARCHAR(50))")
# # print("done")
# mycursor.execute("SHOW TABLES")
# print("Tables in 'mydatabase'")
# for table in mycursor:
#     print(table)
# # insert_query="INSERT INTO customers(name,address) VALUES (%s,%s)" 
# # data=("John","Highway 21")
# # mycursor.execute(insert_query,data)
# # mydb.commit()
# # print(mycursor.rowcount,"record inserted")
# # insert_query="INSERT INTO customers(name,address) VALUES (%s,%s)" 
# # records=[
# #     ('Peter','Lowstreet 4'),
# #     ('Amy','Apple st 652'),
# #     ('Hannah','Mountain 21'),
# #     ('Michael','Valley 345'),
# #     ('Sandy','Ocean blvd 2'),
# #     ('Richard','Sky st 331'),
# # #     ('Susan','One Way 98'),
# # #     ('Vicky','Yellow Garden 2'),
# # #     ('Ben','Park Lane 38'),
# # #     ('William','Central st 954'),
# # #     ('Chuck','Main Road 989'),
# # #     ('Viola','Sideway 1633')
# # # ]
# # mycursor.executemany(insert_query,records)
# # mydb.commit()
# # print(mycursor.rowcount,"records inserted.")
# # mycursor.execute("SELECT * FROM customers")
# # results=mycursor.fetchall()
# # print("Customers Table:")
# # for row in results:
# #     print(row)

# # mycursor.execute("SELECT name,address FROM customers")
# # results=mycursor.fetchall()
# # print("Name and Address from customers: ")
# # for row in results:
# #     print(row)

# # mycursor.execute("SELECT * FROM customers")
# # row=mycursor.fetchone()
# # print("First row from customers: ")
# # print(row)

# query="SELECT * FROM CUSTOMERS WHERE address='Park Lane 38'"
# mycursor.execute(query)
# results=mycursor.fetchall()
# print("Customers with address 'Park Lane 38':")
# for row in results:
#     print(row)

# query="SELECT * FROM customers WHERE address=%s"
# address=("Yellow Garden 2",)
# mycursor.execute(query,address)
# results=mycursor.fetchall()
# print("Customers with address 'Yellow Garden 2':")
# for row in results:
#     print(row)

import pymongo
print("PyMongo Here..")