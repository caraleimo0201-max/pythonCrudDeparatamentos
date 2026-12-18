import pymysql

#Creamos una nueva conexión
connection = pymysql.connect(host='localhost', port=3307, user='root'
            , password='mysql', database='hospital')
print("Conectado a MySql!!!")
sql = "insert into DEPT values (11, 'ONCE', 'ONCE')"
cursor = connection.cursor()
cursor.execute(sql)
registros = cursor.rowcount
print(f"Departamentos insertados: {registros}")
connection.commit()
cursor.close()
sql = "select * from DEPT"
cursor = connection.cursor()
cursor.execute(sql)
for row in cursor:
    print(f"{row[0]} - {row[1]} - {row[2]}")
cursor.close()
print("Fin de programa")