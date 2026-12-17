from services.serviceempleados import serviceEmpleados
from utils.drawempleados import dibujarEmpleados

print("Program empleados Oracle")
service = serviceEmpleados()

print("1.- Todos los empleados")
print("2.- Buscar empleado")
print("3.- Empleados por departamento")
print("4.- Incrementar empleados por oficio")
print("5.- Mostrar empleados por oficio")
print("Seleccione una opcion")

opcion = int(input())

if opcion == 1:
    lista = service.getEmpleados()
    for emp in lista:
        print(f"{emp.idempleado} - {emp.apellido} - {emp.oficio} - {emp.salario} - {emp.departamento}")

elif opcion == 2:
    id = int(input("Introduzca el id del empleado: "))
    empleado = service.buscarEmpleado(id)
    dibujarEmpleados
elif opcion == 3:
    iddept = int(input("Introduzca el id del departamento: "))
    lista = service.getEmpleadosDepartamento(iddept)

    dibujarEmpleados(lista)

elif opcion == 4:
    oficio = input("Introduzca el oficio: ").upper()
    incremento = int(input("Introduzca el incremento salarial: "))
    respuesta = service.incrementarSalarioOficio(oficio, incremento)
    print(f"Empleados modificados: {respuesta}")

    lista = service.getEmpleadosPorOficio(oficio)
    dibujarEmpleados(lista)


elif opcion == 5:
    oficio = input("Introduzca el oficio: ").upper()
    lista = service.getEmpleadosPorOficio(oficio)

    dibujarEmpleados(lista)

print("Fin del programa")

