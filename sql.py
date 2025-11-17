#Importing Required Libraries
import sqlite3 

#Connect to sqlite 
connection= sqlite3.connect("Student.db")

#Create cursor object to create table and records 
cursor = connection.cursor()

#Create the table 
table_info = """
Create table STUDENT(NAME VARCHAR(25), CLASS VARCHAR(25),
SECTION VARCHAR(25), MARKS INT);
"""
cursor.execute(table_info)

#Insert records into table 

cursor.execute("""Insert into STUDENT values ('Krish', 'Data Scientist', 'A', 90)""")
cursor.execute("""Insert into STUDENT values ('Sudhanshu', 'Data Scientist', 'B', 100)""")
cursor.execute("""Insert into STUDENT values ('Darius', 'Data Scientist', 'A', 86)""")
cursor.execute("""Insert into STUDENT values ('Vikas', 'ML', 'C', 89)""")
cursor.execute("""Insert into STUDENT values ('Sagar', 'AI Engineer', 'A', 110)""")

#Display all the records 

print("The inserted records are: ")
data = cursor.execute("""Select * from STUDENT""")

for row in data:
    print(row)

#commit your changes in the database 
connection.commit()
#close the connection
connection.close()

