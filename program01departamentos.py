from services.servicedepartamentos import ServiceDepartamentos
print ("Crud departamentos Oracle")
service = ServiceDepartamentos()
print("1.- Insertar departamento")
print("2.- Eliminar departamento")
print("3.- Modificar departamento")
print("4.- Buscar departamento")
print("5.- Todos los departamentos")
print("Seleccione una opcion")
opcion = int(input())
if (opcion == 1):
    id = int(input("Id del nuevo departamento: "))
    nombre = input("Nombre departamento: ")
    loc = input("Localidad: ")
    respuesta = service.insertarDepartamento(id, nombre, loc)
    print(f"Departamentos insertados: {respuesta}")
elif (opcion == 2):
    id = int(input("Id departamento a eliminar: "))
    respuesta = service.eliminarDepartamento(id)
    print(f"Departamentos eliminados: {respuesta}")

elif (opcion ==3):
   id = int(input("Id del departamento a modificar: "))
   nom = input("Nuevo nombre departamento: ")
   loc = input("Nueva localidad: ")
   respuesta = service.updateDepartamento(id, nom, loc)
   print(f"Departamentos modificados: {respuesta}")

elif (opcion == 4):
     id = int(input("Id del departamento a buscar: "))
     departamento = service.buscarDepartamento(id)
     print(f"{departamento.numero} - {departamento.nombre} - {departamento.localidad}")

elif (opcion == 5):
    lista = service.getDepartamentos()
    for dept in lista:
        print(F"{dept.numero} - {dept.nombre} - {dept.localidad}")
print("Fin del prgarama")


