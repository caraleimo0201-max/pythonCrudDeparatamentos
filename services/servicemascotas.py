from models.mascota import Mascota

class ServiceMascotas:
    def saludando (self):
        return "Saludo desde el servicio mascotas"

    def getMascotas(self):
        #creamos un nuevo objeto mascota
        return Mascota()
        mascota.nombre = "Toby"
        mascota.raza = "Puddle"
        return mascota

    #Netodo para devolver mchas mas mascotas
    def getMuchasMascotas(self):
        #creamos un nuevo objeto mascota
        listaMascotas = []
        gato = Mascota()
        gato.nombre ="Miauu"
        gato.raza = "Persa"
        #Añadimos la mascota a nuestra lista
        listaMascotas.append(gato)
        cangrejo = Mascota()
        cangrejo. nombre = "Chanchito feliz"
        cangrejo.raza = "Cangrejo"
        listaMascotas.append(cangrejo)
        return listaMascotas


