import mysql.connector
import os
from dotenv import load_dotenv
load_dotenv()
try:
    conn = mysql.connector.connect(
    host=os.getenv("DB_HOST"),
    user=os.getenv("DB_USER"),          # 👈 use this, not root
    password=os.getenv("DB_PASSWORD"),
    port=int(os.getenv("DB_PORT")),
    use_pure=True,
    ssl_disabled=True,
    connection_timeout=5,
    database = os.getenv("DB_NAME")
    )
    print("Connected..")
    mycursor = conn.cursor()
except mysql.connector.Error as e:
    print("Coonection Failed")


#create a database on db server
#mycursor.execute("CREATE DATABASE indigo")
#conn.commit()
#print("Database Created..")

#create a table
#mycursor.execute("""
#CREATE TABLE IF NOT EXISTS airport (
#    airport_id INTEGER PRIMARY KEY,
#    code VARCHAR(10) NOT NULL,
#    city VARCHAR(50) NOT NULL,
#    name VARCHAR(255) NOT NULL
#)
#""")
#conn.commit()

#Insert Data To Table 
#mycursor.execute("""
#    INSERT INTO airport VALUES
#    (1,'DEL','New Delhi','IGIA'),
#    (2,'CCU','Kolkata','NSCA'),
#    (3,'BOM','Mumbai','CSMA')
#""") 
#conn.commit()

#Search / Retrieve
#mycursor.execute("SELECT * FROM indigo.airport WHERE airport_id > 1;")
#data = mycursor.fetchall()
#for i in data:
#    print(i[3])

#mycursor.execute("""
#UPDATE airport
#SET city = 'Bombay'
#WHERE airport_id = 3
#""")
#conn.commit()

#mycursor.execute("SELECT * FROM indigo.airport;")
#data = mycursor.fetchall()
#print(data)

#Delete
#mycursor.execute("DELETE FROM airport WHERE airport_id = 3;")
#conn.commit()

# mycursor.execute("SELECT * FROM indigo.airport;")
# data = mycursor.fetchall()
# print(data)
