from services.servicehospitalesmysql import ServiceHospitales
miServicioHospitales = ServiceHospitales();

_saludo = miServicioHospitales.saludo();
print(_saludo);


titulo = "MENÚ PRINCIPAL"
usuario = "Invitado"

while True:
    print(f"\n-------- {titulo} ({usuario}) --------")
    print(f"1. Insertar un Hospital")
    print(f"2. Eliminar Hospital por su ID")
    print(f"3. Modificar Hospital por su ID")
    print(f"4. Mostrar todos los Hospitales")
    print(f"5. Buscar un Hospital por su ID")
    print(f"6. Salir")

    opcion = input("Elige una opción (1-6): ").strip()

    if opcion == "1":
        print(f"\nHas elegido la opción {opcion}: ejecutando tarea 1.");
        _hospitalCOD = int(input("Introduzca el Codigo: "));
        _nombre = input("Introduzca el nombre: ");
        _direccion = input("Introduzca la direccion: ");
        _telefono = input("Introduzca el telefono: ");
        _numCama = int(input("Introduzca el nº de camas: "));
        registros = miServicioHospitales.insertarHospital(_hospitalCOD, _nombre, _direccion, _telefono, _numCama);
        print(f"\n------ se ha/n insertado {registros} registro/s ------");
    elif opcion == "2":
        print(f"\nHas elegido la opción {opcion}: ejecutando tarea 2.");
        _hospitalCOD = int(input("Introduzca el Codigo: "));
        registros = miServicioHospitales.eliminarHospital(_hospitalCOD);
        print(f"\n------ se ha/n eliminado {registros} registro/s ------");
    elif opcion == "3":
        print(f"\nHas elegido la opción {opcion}: ejecutando tarea 3.")
        _hospitalCOD = int(input("Introduzca el Codigo: "));
        _nombre = input("Introduzca el nombre: ");
        _direccion = input("Introduzca la direccion: ");
        _telefono = input("Introduzca el telefono: ");
        _numCama = int(input("Introduzca el nº de camas: "));
        registros = miServicioHospitales.modificarHospital(_hospitalCOD, _nombre, _direccion, _telefono, _numCama);
        print(f"\n------ se ha/n modificado {registros} registro/s -----");
    elif opcion == "4":
        print(f"\nHas elegido la opción {opcion}: ejecutando tarea 4.")
        print(f"\nListado de Hospitales");
        print(f"------------------------");
        _listadoHospitales = miServicioHospitales.buscarTodos();
        for hospital in _listadoHospitales:
            print(f" · Numero: {hospital.hospital_cod} - Nombre: {hospital.nombre} - Direccion: {hospital.direccion} - Telefono: {hospital.telefono} - Nº Camas: {hospital.num_cama}");
    elif opcion == "5":
        print(f"\nHas elegido la opción {opcion}: ejecutando tarea 5.")    
        _hospitalCOD = int(input("Introduzca el Codigo: "));
        elHospital = miServicioHospitales.buscarUn(_hospitalCOD);
        print(f" · Numero: {elHospital.hospital_cod} - Nombre: {elHospital.nombre} - Direccion: {elHospital.direccion} - Telefono: {elHospital.telefono} - Nº Camas: {elHospital.num_cama}");
    elif opcion == "6":
        print(f"\n¡Hasta luego, {usuario}!\n")
        break
    else:
        print(f"\nLa opción '{opcion}' no es válida. Introduce un número del 1 al 6.")
