import sqlite3
conn=sqlite3.connect("test.db")
print("create database successfully")
conn.execute('''create table company
    (id INT PRIMARY KEY,
     name text NOT NULL,
     age INT NOT NULL,
     address char[50],
     salary real)''')
print("Table created succesfully")
conn.excecute('''insert into company
              (id,name,age,address,salary)
values(101,'abcd',32,'cidco',50000)''');
