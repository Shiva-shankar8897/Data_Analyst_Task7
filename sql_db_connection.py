import pyodbc 

conn= pyodbc.connect(" Driver={SQL Server}; Server=DESKTOP-HAJTHVE\SQLEXPRESS; Databse=Ecommerce; Trusted_Connection=Yes")

pyodbc.drivers()

# query = " create table sql_python_table(Id int primary key, Name varchar(50), Age int) "

# cursor= conn.cursor()
# cursor.execute(query)
# conn.commit()
# cursor.close()
# conn.close()

# query= " insert into sql_python_table(Id,Name,Age) values(1,'Shiva',25),(2,'Shankar',26)"

# cursor= conn.cursor()
# cursor.execute(query)
# conn.commit()
# cursor.close()
# conn.close()

query= " update sql_python_table set Name='Shanku' where Id=1"
cursor= conn.cursor()
cursor.execute(query)
conn.commit()
cursor.close()
conn.close()
