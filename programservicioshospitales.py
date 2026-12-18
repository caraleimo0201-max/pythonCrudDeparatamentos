
from services.servicehospitalesmysql import serviceHospitales


def dibujarHospitales(lista):
    for hosp in lista:
        print(f"{hosp.idhospital} - {hosp.nombre} - {hosp.direccion} - {hosp.telefono} - {hosp.camas}")


print("Programa Hospitales MySQL")

service = serviceHospitales()

print("1.- Mostrar todos los hospitales")
print("2.- Buscar hospital por ID")
print("3.- Insertar hospital")
print("4.- Eliminar hospital")
print("5.- Modificar hospital")

opcion = int(input("Seleccione una opcion: "))

if opcion == 1:
    lista = service.getHospitales()
    dibujarHospitales(lista)

elif opcion == 2:
    idhospital = int(input("Introduzca el ID del hospital: "))
    hospital = service.buscarHospital(idhospital)

    if hospital is not None:
        dibujarHospitales([hospital])
    else:
        print("Hospital no encontrado")

elif opcion == 3:
    idhospital = int(input("Introduzca el ID del hospital: "))
    nombre = input("Introduzca el nombre: ")
    direccion = input("Introduzca la direccion: ")
    telefono = input("Introduzca el telefono: ")
    camas = int(input("Introduzca el numero de camas: "))

    respuesta = service.insertarHospital(
        idhospital, nombre, direccion, telefono, camas
    )

    print(f"Hospitales insertados: {respuesta}")

elif opcion == 4:
    idhospital = int(input("Introduzca el ID del hospital: "))
    respuesta = service.eliminarHospital(idhospital)

    print(f"Hospitales eliminados: {respuesta}")

elif opcion == 5:
    idhospital = int(input("Introduzca el ID del hospital: "))
    nombre = input("Introduzca el nuevo nombre: ")
    direccion = input("Introduzca la nueva direccion: ")
    telefono = input("Introduzca el nuevo telefono: ")
    camas = int(input("Introduzca el nuevo numero de camas: "))

    respuesta = service.modificarHospital(
        idhospital, nombre, direccion, telefono, camas
    )

    print(f"Hospitales modificados: {respuesta}")

else:
    print("Opcion incorrecta")

print("Fin del programa")
