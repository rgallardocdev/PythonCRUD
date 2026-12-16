from services.servicemascotas import ServiceMascotas
miServicioMascotas = ServiceMascotas()

print (miServicioMascotas.saludo());

miMascota = miServicioMascotas.getMascota();
print (f"\nNombre: {miMascota.nombre} - Raza: {miMascota.raza} - Edad: {miMascota.edad} - Peso: {miMascota.peso} - Color: {miMascota.color}");

print(f"\nListado de mascotas");
print(f"-------------------")
_listaMascotas = miServicioMascotas.getMuchasMascotas()
for mascota in _listaMascotas:
    print (f"Nombre: {mascota.nombre} - Raza: {mascota.raza} - Edad: {mascota.edad} - Peso: {mascota.peso} - Color: {mascota.color}");