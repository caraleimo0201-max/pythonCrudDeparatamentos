
import pymysql
from models.hospital import Hospital


class serviceHospitales:

    def __init__(self):
        self.conexion = pymysql.connect(
            host="localhost",
            user="root",
            password='mysql',
            database="hospital"
        )

    def getHospitales(self):
        sql = "SELECT HOSPITAL_COD, NOMBRE, DIRECCION, TELEFONO, NUM_CAMA FROM HOSPITAL"
        cursor = self.conexion.cursor()
        cursor.execute(sql)

        lista = []

        for row in cursor:
            hosp = Hospital()
            hosp.idhospital = row[0]
            hosp.nombre = row[1]
            hosp.direccion = row[2]
            hosp.telefono = row[3]
            hosp.camas = row[4]
            lista.append(hosp)

        cursor.close()
        return lista

    def buscarHospital(self, idhospital):
        sql = "SELECT HOSPITAL_COD, NOMBRE, DIRECCION, TELEFONO, NUM_CAMA FROM HOSPITAL WHERE HOSPITAL_COD = %s"
        cursor = self.conexion.cursor()
        cursor.execute(sql, (idhospital, ))

        row = cursor.fetchone()
        cursor.close()

        if row is None:
            return None

        hosp = Hospital()
        hosp.idhospital = row[0]
        hosp.nombre = row[1]
        hosp.direccion = row[2]
        hosp.telefono = row[3]
        hosp.camas = row[4]

        return hosp

    def insertarHospital(self, idhospital, nombre, direccion, telefono, camas):
        sql = """INSERT INTO HOSPITAL
                 (HOSPITAL_COD, NOMBRE, DIRECCION, TELEFONO, NUM_CAMA)
                 VALUES (%s, %s, %s, %s, %s)"""

        cursor = self.conexion.cursor()
        cursor.execute(sql, (idhospital, nombre, direccion, telefono, camas))

        respuesta = cursor.rowcount
        self.conexion.commit()
        cursor.close()

        return respuesta

    def eliminarHospital(self, idhospital):
        sql = "DELETE FROM HOSPITAL WHERE HOSPITAL_COD = %s"

        cursor = self.conexion.cursor()
        cursor.execute(sql, (idhospital, ))

        respuesta = cursor.rowcount
        self.conexion.commit()
        cursor.close()

        return respuesta

    def modificarHospital(self, idhospital, nombre, direccion, telefono, camas):
        sql = """UPDATE HOSPITAL
                 SET NOMBRE = %s, DIRECCION = %s,
                 TELEFONO = %s, NUM_CAMA = %s
                 WHERE HOSPITAL_COD = %s"""

        cursor = self.conexion.cursor()
        cursor.execute(sql, (nombre, direccion, telefono, camas, idhospital))

        respuesta = cursor.rowcount
        self.conexion.commit()
        cursor.close()

        return respuesta




        
       
    
        




        


        

        
        









    
