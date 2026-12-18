import pymysql
from models.empleado import Empleado

class ServiceEmpleados:
    def __init__(self):
        self.connection =pymysql.connect(host='localhost', port=3307, user='root'
            , password='mysql', database='hospital')
    
    def getEmpleados(self):
        sql = "select * from EMP"
        cursor = self.connection.cursor()
        cursor.execute(sql)
        lista = []
        for row in cursor:
            emp = Empleado()
            emp.idempleado = row[0]
            emp.apellido = row[1]
            emp.oficio = row[2]
            emp.salario = row[5]
            emp.departamento = row[7]
            lista.append(emp)
        cursor.close()
        return lista
    
    def buscarEmpleado(self, id):
        sql = "select * from EMP where EMP_NO=%s"
        cursor = self.connection.cursor()
        cursor.execute(sql, (id, ))
        row = cursor.fetchone()
        emp = Empleado()
        emp.idempleado = row[0]
        emp.apellido = row[1]
        emp.oficio = row[2]
        emp.salario = row[5]
        emp.departamento = row[7]
        cursor.close()
        return emp
    
    def getEmpleadosDepartamento(self, iddept):
        sql = "select * from EMP where DEPT_NO=%s"
        cursor = self.connection.cursor()
        cursor.execute(sql, (iddept, ))
        lista = []
        for row in cursor:
            emp = Empleado()
            emp.idempleado = row[0]
            emp.apellido = row[1]
            emp.oficio = row[2]
            emp.salario = row[5]
            emp.departamento = row[7]
            lista.append(emp)
        cursor.close()
        return lista
    
    def incrementarSalarioOficios(self, incremento, oficio):
        sql = "update EMP set SALARIO = SALARIO + %s where upper(OFICIO)=upper(%s)"
        cursor = self.connection.cursor()
        cursor.execute(sql, (incremento, oficio, ))
        registros = cursor.rowcount
        self.connection.commit()
        cursor.close()
        return registros
    
    def getEmpleadosOficio(self, oficio):
        sql = "select * from EMP where upper(OFICIO)=upper(%s)"
        cursor = self.connection.cursor()
        cursor.execute(sql, (oficio, ))
        lista = []
        for row in cursor:
            emp = Empleado()
            emp.idempleado = row[0]
            emp.apellido = row[1]
            emp.oficio = row[2]
            emp.salario = row[5]
            emp.departamento = row[7]
            lista.append(emp)
        cursor.close()
        return lista

         





 
        






