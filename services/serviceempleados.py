import oracledb
from models.empleado import Empleado

class serviceEmpleados:
    def __init__(self):
        self.conexion = oracledb.connect(
            user="system",
            password="oracle",
            dsn="localhost/xe"
        )

    def getEmpleados(self):
        sql = "SELECT EMP_NO, APELLIDO, OFICIO, SALARIO, DEPT_NO FROM EMP"
        cursor = self.conexion.cursor()
        cursor.execute(sql)

        lista = []

        for row in cursor:
            emp = Empleado()
            emp.idempleado = row[0]
            emp.apellido = row[1]
            emp.oficio = row[2]
            emp.salario = row[3]
            emp.departamento = row[4]
            lista.append(emp)

        cursor.close()
        return lista

    def buscarEmpleado(self, idempleado):
        sql = "select * from EMP where EMP_NO = :idempleado"
        cursor = self.conexion.cursor()
        cursor.execute(sql, (idempleado, ))
        row = cursor.fetchone()
        emp = Empleado()
        emp.idempleado = row[0]
        emp.apellido = row[1]
        emp.oficio = row[2]
        emp.salario = row[5]
        emp.departamento = row[7]
        cursor.close()
        return emp

    def getEmpleadosDepartamento(self, iddepartamento):
        sql = "select * from EMP where DEPT_NO =:iddepartamento"
        cursor = self.conexion.cursor()
        cursor.execute(sql, (iddepartamento, ))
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

    def getIncrementarEmpleadosOficio(self, oficio, incremento):
        sql = "update EMP set Salario = salario + :incremento where upper (OFICIO) =upper:(oficio)"
        cursor = self.conexion.cursor()
        cursor.execute(sql, (incremento, oficio, ))
        registros = cursor.rowcount
        self.conexion.commit()
        cursor.close()
        return registros

    def getEmpleadosPorOficio(self, oficio):
        sql = "select * from EMP where upper (OFICIO) = upper():oficio)"
        cursor = self.conexion.cursor()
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



         





 
        






