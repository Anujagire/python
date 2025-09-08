conn=sqlite3.connect('test.db')
print("create database successfully")
conn.execute('''create table company
             (id INT PRIMARY KEY,
              name text NOT NULL,
              age INT NOT NULL,
              address char[20],
              salary real,)''')
print("table create successfully");
             
