import oracledb

from models.empleado import Empleado

class ServiceEmpleados:
    def __init__(self):
        self.miConnection = oracledb.connect(user="system", password="oracle", dsn="localhost/xe");

    def saludo(self):
        return "\nBienvenido al servicio CRUD de empleados";

    def eliminarEmpleado(self, idEmpleado):
        miCursor = self.miConnection.cursor();
        miSql = "delete from emp where emp_no = :param1";
        miCursor.execute(miSql, (idEmpleado,));
        registros = miCursor.rowcount;
        self.miConnection.commit();
        miCursor.close();
        return registros;

    def insertarEmpleado(self, idEmpleado, apellido, oficio, dir, fecha, salario, comision, idDepartamento):
        miCursor = self.miConnection.cursor();
        miSql = "insert into emp values(:param1, :param2, :param3, :param4, :param5, :param6, :param7, :param8)";
        miCursor.execute(miSql, (idEmpleado, apellido, oficio, dir, fecha, salario, comision, idDepartamento,));
        registros = miCursor.rowcount;
        self.miConnection.commit();
        miCursor.close();
        return registros;

    def modificarEmpleado(self, idEmpleado, apellido, oficio, dir, fecha, salario, comision, idDepartamento):
        miCursor = self.miConnection.cursor();
        miSql = "update emp set apellido=:param1, oficio=:param2, dir=:param3, fecha_alt=:param4, salario=:param5, comision=:param6, dept_no=:param7 where emp_no=:param8";
        miCursor.execute(miSql, (apellido, oficio, dir, fecha, salario, comision, idDepartamento, idEmpleado,));
        registros = miCursor.rowcount;
        self.miConnection.commit();
        miCursor.close();
        return registros;

    def incrementarSalario(self, oficio, salario):
        miCursor = self.miConnection.cursor();
        miSql = "UPDATE emp SET salario = salario + :param1 WHERE oficio = :param2";
        miCursor.execute(miSql, (salario, oficio,));
        registros = miCursor.rowcount;
        self.miConnection.commit();
        miCursor.close();
        return registros;

    def TodosEmpleados(self):
        miCursor = self.miConnection.cursor();
        miSql = "Select * from emp order by 1";
        miCursor.execute(miSql);
        listaEmpleados = [];
        for idEmpleado, apellido, oficio, dir, fecha, salario, comision, idDepartamento in miCursor:
            miEmpleado = Empleado();
            miEmpleado.idEmpleado = idEmpleado;
            miEmpleado.apellido = apellido;
            miEmpleado.oficio = oficio;
            miEmpleado.salario = salario;
            miEmpleado.idDepartamento = idDepartamento;
            listaEmpleados.append(miEmpleado);
        miCursor.close();
        return listaEmpleados;

    def unEmpleadoporIdEmpleado(self, idEmpleado):
        miEmpleado = Empleado();
        miCursor = self.miConnection.cursor();
        miSql = "select * from emp where emp_no = :param1";
        miCursor.execute(miSql, (idEmpleado,));
        miRow = miCursor.fetchone();
        miEmpleado.idEmpleado = miRow[0];
        miEmpleado.apellido = miRow[1];
        miEmpleado.oficio = miRow[2];
        miEmpleado.salario = miRow[5];
        miEmpleado.idDepartamento = miRow[7];
        miCursor.close();
        return miEmpleado;

    def TodosEmpleadosporIdDepartamento(self, idDepartamento):
        miCursor = self.miConnection.cursor();
        miSql = "Select * from emp where dept_no = :param1";
        miCursor.execute(miSql, (idDepartamento,));
        listaEmpleados = [];
        for idEmpleado, apellido, oficio, dir, fecha, salario, comision, idDepartamento in miCursor:
            miEmpleado = Empleado();
            miEmpleado.idEmpleado = idEmpleado;
            miEmpleado.apellido = apellido;
            miEmpleado.oficio = oficio;
            miEmpleado.salario = salario;
            miEmpleado.idDepartamento = idDepartamento;
            listaEmpleados.append(miEmpleado);
        miCursor.close();
        return listaEmpleados;

    def TodosEmpleadosporOficio(self, oficio):
        miCursor = self.miConnection.cursor();
        miSql = "Select * from emp where oficio = :param1";
        miCursor.execute(miSql, (oficio,));

        # puedo CAMBIAR ESTE CODIGO por este otro, para que se puedan identificar
        # los nombres de los campos de la tabla
        # listaEmpleados = [];
        # for idEmpleado, apellido, oficio, dir, fecha, salario, comision, idDepartamento in miCursor:
        #     miEmpleado = Empleado();
        #     miEmpleado.idEmpleado = idEmpleado;
        #     miEmpleado.apellido = apellido;
        #     miEmpleado.oficio = oficio;
        #     miEmpleado.salario = salario;
        #     miEmpleado.idDepartamento = idDepartamento;
        #     listaEmpleados.append(miEmpleado);

        # Convierte cada fila en un diccionario { 'NOMBRE_CAMPO': valor }
        columnas = [col[0] for col in miCursor.description]
        miCursor.rowfactory = lambda *args: dict(zip(columnas, args))

        listaEmpleados = []
        for fila in miCursor:
            miEmpleado = Empleado()
            miEmpleado.idEmpleado = fila['EMP_NO']
            miEmpleado.apellido = fila['APELLIDO']
            miEmpleado.oficio = fila['OFICIO']
            miEmpleado.salario = fila['SALARIO']
            miEmpleado.idDepartamento = fila['DEPT_NO']
            listaEmpleados.append(miEmpleado)
        miCursor.close();
        return listaEmpleados;
