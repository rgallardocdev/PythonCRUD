from models.mascota import Mascota

class ServiceMascotas:
    def saludo(self):
        return "Hola, soy un servicio de mascotas";

    def getMascota(self):
        miMascota = Mascota();
        miMascota.nombre = "ayax";
        miMascota.raza = "Yorkshire";
        miMascota.edad = 5;
        miMascota.peso = 4;
        miMascota.color = "marron";
        return miMascota;

    def getMuchasMascotas(self):
        listaMascotas = [];
        gato = Mascota();
        gato.nombre = "blacky";
        gato.raza = "comun";
        gato.edad = 3;
        gato.peso = 5;
        gato.color = "negro";
        listaMascotas.append(gato);
        perro = Mascota();
        perro.nombre = "ayax";
        perro.raza = "Yorkshire";
        perro.edad = 5;
        perro.peso = 4;
        perro.color = "marron";
        listaMascotas.append(perro);
        return listaMascotas;


