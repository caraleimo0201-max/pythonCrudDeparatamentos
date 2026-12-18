from services.serviceempleadosmysql import ServiceEmpleados # type: ignore
from utils.drawempleados import dibujarEmpleados
print("Program empleados Oracle")
service = ServiceEmpleados()
print("1.- Todos los empleados")
print("2.- Buscar empleado")
print("3.- Empleados por departamento")
print("4.- Incrementar salarios por oficio")
print("Seleccione una opción")
opcion = int(input())
if (opcion == 1):
    lista = service.getEmpleados()
    dibujarEmpleados(lista)
elif (opcion == 2):
    id = int(input("Introduzca id de empleado: "))
    empleado = service.buscarEmpleado(id)
    print(f"{empleado.idempleado} - {empleado.apellido} - {empleado.oficio} - {empleado.salario} - {empleado.departamento}")
elif (opcion == 3):
    iddept = int(input("Id de Departamento: "))
    lista = service.getEmpleadosDepartamento(iddept)
    dibujarEmpleados(lista)
elif (opcion == 4):
    oficio = input("Introduzca oficio: ")
    incremento = int(input("Incremento salarial: "))
    respuesta = service.incrementarSalarioOficios(incremento, oficio)
    print(f"Empleados con suerte: {respuesta}")
    lista = service.getEmpleadosOficio(oficio)
    dibujarEmpleados(lista)
print("Fin de programa")

