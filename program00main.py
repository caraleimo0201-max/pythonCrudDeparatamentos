from services.servicemascotas import ServiceMascotas
print("Probando servicios")
service = ServiceMascotas()
respuesta = service.saludando()
print(respuesta)
mascota = service.getMascotas()
print(F"Nombre: {mascota.nombre} -Raza: {mascota.raza}")
lista = service.getMuchasMascotas()
for mascota in lista:
   print(F"{mascota.nombre} - Raza: {mascota.raza}")
                                                 
print("Fin del programa")