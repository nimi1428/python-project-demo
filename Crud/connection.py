import mysql.connector

# ============= for connection ============
mydb = mysql.connector.connect(host = "localhost",user = "root", passwd="Nimisha@1428", database="DemoDatabase")

# ============ for execute we have to connect cursor =============

mycursor = mydb.cursor()

# ========== execute query operation ==========

# mycursor.execute("Show Databases")
# for i in mycursor:
#     print(i)


mycursor.execute("SELECT * FROM Student")
# ======= to store data in variable ===============
result = mycursor.fetchall()
for i in result:
    print(i)