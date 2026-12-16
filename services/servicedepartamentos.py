import oracledb
from models.departamento import Departamento

class ServiceDepartamentos:
    def __init__(self):
        self.conexion = oracledb.connect(user="system", password="oracle", dsn="localhost/xe")


    def insertarDepartamento(self, id, nombre, localidad):
        sql ="insert into DEPT values (:id, :nom, :loc)"
        cursor = self.conexion.cursor()
        cursor.execute(sql, (id, nombre, localidad, ))
        registros = cursor.rowcount
        self.conexion.commit()
        cursor.close()
        return registros

    def eliminarDepartamento(self, iddepartamento):
        sql = "delete from DEPT where dept_no = :id"
        cursor = self.conexion.cursor()
        cursor.execute(sql, (iddepartamento, ))
        registros = cursor.rowcount
        self.conexion.commit()
        cursor.close()
        return registros

    def updateDepartamento(self, id, nuevonombre, nuevolocalidad):
        sql = "Update DEPT set DNOMBRE = :nom, LOC=:loc where dept_no = :id"
        cursor = self.conexion.cursor()
        cursor.execute(sql, (nuevonombre, nuevolocalidad, id, ))
        registros = cursor.rowcount
        self.conexion.commit()
        cursor.close()
        return registros 

    def buscarDepartamento(self, iddepartamento):
        sql = "select * from DEPT where DEPT_NO=:id"
        cursor = self.conexion.cursor()
        cursor.execute(sql, (iddepartamento, ))
        #leemos la primera y unica fila
        row = cursor.fetchone()
        #debemos transformar nuestro row  a model (departamento)
        model = Departamento()
        model.numero = row[0]
        model.nombre = row[1]
        model.localidad = row[2]
        #cerramos el cursor 
        cursor.close()
        return model

    def getDepartamentos(self):
        sql = "select * from DEPT"
        cursor = self.conexion.cursor()
        cursor = cursor.execute(sql)
        lista = []
        for row in cursor:
            model = Departamento()
            model.numero = row[0]
            model.nombre = row[1]
            model.localidad = row[2]
            lista.append(model)
        cursor.close()
        return lista



        


