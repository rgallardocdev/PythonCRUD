from services.servicedepartamentos import ServiceDepartamentos
miServicioDepartamentos = ServiceDepartamentos();

_saludo = miServicioDepartamentos.saludo();
print (_saludo);

titulo = "MENÚ PRINCIPAL"
usuario = "Invitado"

while True:
    print(f"\n-------- {titulo} ({usuario}) --------")
    print(f"1. Insertar Departamento")
    print(f"2. Eliminar Departamento")
    print(f"3. Modificar Departamento")
    print(f"4. Mostrar todos los Departamentos")
    print(f"5. Buscar un Departamento")
    print(f"6. Salir")

    opcion = input("Elige una opción (1-6): ").strip()

    if opcion == "1":
        print(f"\nHas elegido la opción {opcion}: ejecutando tarea 1.");
        _idDepartamento = int(input("Introduzca el ID: "));
        _nombre = input("Introduzca el nombre: ");
        _localidad = input("Introduzca la localidad: ");
        registros = miServicioDepartamentos.insertarDepartamento(_idDepartamento, _nombre, _localidad);
        print(f"\n------ se ha/n insertado {registros} registro/s ------");
    elif opcion == "2":
        print(f"\nHas elegido la opción {opcion}: ejecutando tarea 2.");
        _idDepartamento = int(input("Introduzca el ID: "));
        registros = miServicioDepartamentos.eliminarDepartamento(_idDepartamento);
        print(f"\n------ se ha/n eliminado {registros} registro/s ------");
    elif opcion == "3":
        print(f"\nHas elegido la opción {opcion}: ejecutando tarea 3.")
        _idDepartamento = int(input("Introduzca el ID: "));
        _nombre = input("Introduzca el nombre: ");
        _localidad = input("Introduzca la localidad: ");
        registros = miServicioDepartamentos.modificarDepartamento(_idDepartamento, _nombre, _localidad);
        print(f"\n------ se ha/n modificado {registros} registro/s -----");
    elif opcion == "4":
        print(f"\nHas elegido la opción {opcion}: ejecutando tarea 4.")
        print(f"\nListado de departamentos");
        print(f"------------------------");
        _listadoDepartamentos = miServicioDepartamentos.todosDepartamentos();
        for dpto in _listadoDepartamentos:
            print(f" · Numero: {dpto.numero} - Nombre: {dpto.nombre} - Localidad: {dpto.localidad}");
    elif opcion == "5":
        print(f"\nHas elegido la opción {opcion}: ejecutando tarea 5.")    
        _idDepartamento = int(input("Introduzca el ID: "));
        elDepartamento = miServicioDepartamentos.unDepartamento(_idDepartamento);
        print(f"\n Numero: {elDepartamento.numero} - Nombre: {elDepartamento.nombre} - Localidad: {elDepartamento.localidad}");
    elif opcion == "6":
        print(f"\n¡Hasta luego, {usuario}!\n")
        break
    else:
        print(f"\nLa opción '{opcion}' no es válida. Introduce un número del 1 al 6.")
