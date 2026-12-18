from services.serviceempleadosmysql import ServiceEmpleados
from utils.mostrarEmpleado import mostrarEmpleado
from datetime import datetime

def dibujarEmpleados(_listadoEmpleados):
    for emp in _listadoEmpleados:
        print(f" · idEmpleado: {emp.idEmpleado} - Apellido: {emp.apellido} - Oficio: {emp.oficio} - Salario: {emp.salario} - idDepartamento: {emp.idDepartamento} ");

miServicioEmpleados = ServiceEmpleados();

_saludo = miServicioEmpleados.saludo();
print(_saludo);

titulo = "MENÚ PRINCIPAL"
usuario = "Invitado"

while True:
    print(f"\n-------- {titulo} ({usuario}) --------")
    print(f"1. Insertar Empleado")
    print(f"2. Eliminar Empleado")
    print(f"3. Modificar Empleado")
    print(f"4. Mostrar todos los Empleados")
    print(f"5. Buscar Empleado por su ID de Empleado")
    print(f"6. Buscar Empleado/s por su ID de Departamento")
    print(f"7. Incrementar salario por su oficio")
    print(f"8. Buscar Empleado/s por su oficio")
    print(f"9. Salir")

    opcion = input("Elige una opción (1-9): ").strip()

    if opcion == "1":
        print(f"\nHas elegido la opción {opcion}: ejecutando tarea 1.");
        _idEmpleado = int(input("Introduzca el ID del Empleado: "));
        _apellido = input("Introduzca el apellido: ");
        _oficio = input("Introduzca el oficio: ");
        _dir = 0;
        _fecha = datetime.now().replace(hour=0, minute=0, second=0, microsecond=0);
        _salario = int(input("Introduzca el salario: "));
        _comision = 0;
        _idDepartamento = int(input("Introduzca el ID del departamento: "));
        registros = miServicioEmpleados.insertarEmpleado(_idEmpleado,_apellido,_oficio,_dir,_fecha,_salario,_comision,_idDepartamento);
        print(f"\n------ se ha/n insertado {registros} registro/s ------");
    elif opcion == "2":
        print(f"\nHas elegido la opción {opcion}: ejecutando tarea 2.");
        _idEmpleado = int(input("Introduzca el ID del Empleado: "));
        registros = miServicioEmpleados.eliminarEmpleado(_idEmpleado);
        print(f"\n------ se ha/n eliminado {registros} registro/s ------");
    elif opcion == "3":
        print(f"\nHas elegido la opción {opcion}: ejecutando tarea 3.")
        _idEmpleado = int(input("Introduzca el ID del Empleado: "));
        _apellido = input("Introduzca el apellido: ");
        _oficio = input("Introduzca el oficio: ");
        _dir = 0;
        _fecha = datetime.now().replace(hour=0, minute=0, second=0, microsecond=0);
        _salario = int(input("Introduzca el salario: "));
        _comision = 0;
        _idDepartamento = int(input("Introduzca el ID del departamento: "));
        registros = miServicioEmpleados.modificarEmpleado(_idEmpleado,_apellido,_oficio,_dir,_fecha,_salario,_comision,_idDepartamento);
        print(f"\n------ se ha/n modificado {registros} registro/s -----");
    elif opcion == "4":
        print(f"\nHas elegido la opción {opcion}: ejecutando tarea 4.")
        print(f"\nListado de Empleados");
        print(f"------------------------");
        _listadoEmpleados = miServicioEmpleados.TodosEmpleados();
        dibujarEmpleados(_listadoEmpleados);
    elif opcion == "5":
        print(f"\nHas elegido la opción {opcion}: ejecutando tarea 5.")    
        _idEmpleado = int(input("Introduzca el ID del Empleado: "));
        elEmpleado = miServicioEmpleados.unEmpleadoporIdEmpleado(_idEmpleado);
        mostrarEmpleado(elEmpleado);
    elif opcion == "6":
        print(f"\nHas elegido la opción {opcion}: ejecutando tarea 6.")    
        _idDepartamento = int(input("Introduzca el ID de Departamento: "));
        _listadoEmpleados = miServicioEmpleados.TodosEmpleadosporIdDepartamento(_idDepartamento);
        dibujarEmpleados(_listadoEmpleados);
    elif opcion == "7":
        print(f"\nHas elegido la opción {opcion}: ejecutando tarea 7.")    
        _salario = int(input("Introduzca la cantidad que desea incrementar: "));
        _oficio = input("Introduzca el oficio: ");
        registros = miServicioEmpleados.incrementarSalario(_oficio, _salario);
        print(f"\n------ se ha/n modificado {registros} registro/s -----");
    elif opcion == "8":
        print(f"\nHas elegido la opción {opcion}: ejecutando tarea 8.")    
        _oficio = input("Introduzca el oficio: ");
        _listadoEmpleados = miServicioEmpleados.TodosEmpleadosporOficio(_oficio);
        dibujarEmpleados(_listadoEmpleados);
        for emp in _listadoEmpleados:
            print(f" · idEmpleado: {emp.idEmpleado} - Apellido: {emp.apellido} - Oficio: {emp.oficio} - Salario: {emp.salario} - idDepartamento: {emp.idDepartamento} ");
    elif opcion == "9":
        print(f"\n¡Hasta luego, {usuario}!\n")
        break
    else:
        print(f"\nLa opción '{opcion}' no es válida. Introduce un número del 1 al 7.")
