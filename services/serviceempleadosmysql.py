import pymysql
from models.empleado import Empleado

class ServiceEmpleados:
    def __init__(self):
        self.miConnection = pymysql.connect(host='localhost', port=3307, user='root', password='mysql', database='hospital');
    def saludo(self):
        return "\nBienvenido al servicio CRUD de empleados";

    def eliminarEmpleado(self, idEmpleado):
        miCursor = self.miConnection.cursor();
        miSql = "delete from EMP where emp_no = %s";
        miCursor.execute(miSql, (idEmpleado,));
        registros = miCursor.rowcount;
        self.miConnection.commit();
        miCursor.close();
        return registros;

    def insertarEmpleado(self, idEmpleado, apellido, oficio, dir, fecha_alt, salario, comision, idDepartamento):
        miCursor = self.miConnection.cursor();
        miSql = "insert into EMP values(%s, %s, %s, %s, %s, %s, %s, %s)";
        miCursor.execute(miSql, (idEmpleado, apellido, oficio, dir, fecha_alt, salario, comision, idDepartamento,));
        registros = miCursor.rowcount;
        self.miConnection.commit();
        miCursor.close();
        return registros;

    def modificarEmpleado(self, idEmpleado, apellido, oficio, dir, fecha_alt, salario, comision, idDepartamento):
        miCursor = self.miConnection.cursor();
        miSql = "update EMP set apellido=%s, oficio=%s, dir=%s, fecha_alt=%s, salario=%s, comision=%s, dept_no=%s where emp_no=%s";
        miCursor.execute(miSql, (apellido, oficio, dir, fecha_alt, salario, comision, idDepartamento, idEmpleado,));
        registros = miCursor.rowcount;
        self.miConnection.commit();
        miCursor.close();
        return registros;

    def incrementarSalario(self, oficio, salario):
        miCursor = self.miConnection.cursor();
        miSql = "UPDATE EMP SET salario = salario + %s WHERE oficio = %s";
        miCursor.execute(miSql, (salario, oficio,));
        registros = miCursor.rowcount;
        self.miConnection.commit();
        miCursor.close();
        return registros;

    def TodosEmpleados(self):
        miCursor = self.miConnection.cursor();
        miSql = "Select * from EMP order by 1";
        miCursor.execute(miSql);
        listaEmpleados = [];
        for idEmpleado, apellido, oficio, dir, fecha_alt, salario, comision, idDepartamento in miCursor:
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
        miCursor = self.miConnection.cursor()
        miSql = "SELECT * FROM EMP WHERE emp_no = %s"
        miCursor.execute(miSql, (idEmpleado,))
        registro = miCursor.fetchone()

        if registro:
            columnas = [col[0].upper() for col in miCursor.description]
            fila = dict(zip(columnas, registro))
            miCursor.close()

            miEmpleado = Empleado()
            miEmpleado.idEmpleado = int(fila['EMP_NO'])
            miEmpleado.apellido = fila['APELLIDO']
            miEmpleado.oficio = fila['OFICIO']
            miEmpleado.salario = fila['SALARIO']
            miEmpleado.idDepartamento = fila['DEPT_NO']
            return miEmpleado
        miCursor.close();
        return None
    
    def TodosEmpleadosporIdDepartamento(self, idDepartamento):
        miCursor = self.miConnection.cursor();
        miSql = "Select * from EMP where dept_no = %s";
        miCursor.execute(miSql, (idDepartamento,));
        listaEmpleados = [];
        for idEmpleado, apellido, oficio, dir, fecha_alt, salario, comision, idDepartamento in miCursor:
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
        miSql = "Select * from EMP where oficio = %s";
        miCursor.execute(miSql, (oficio,));

        # puedo CAMBIAR ESTE CODIGO por este otro, para que se puedan identificar
        # los nombres de los campos de la tabla
        # listaEmpleados = [];
        # for idEmpleado, apellido, oficio, dir, fecha_alt, salario, comision, idDepartamento in miCursor:
        #     miEmpleado = Empleado();
        #     miEmpleado.idEmpleado = idEmpleado;
        #     miEmpleado.apellido = apellido;
        #     miEmpleado.oficio = oficio;
        #     miEmpleado.salario = salario;
        #     miEmpleado.idDepartamento = idDepartamento;
        #     listaEmpleados.append(miEmpleado);

        columnas = [col[0] for col in miCursor.description]
        listaEmpleados = []

        for registro in miCursor:
            fila = dict(zip(columnas, registro))
            
            miEmpleado = Empleado()
            miEmpleado.idEmpleado = int(fila['EMP_NO'])
            miEmpleado.apellido = fila['APELLIDO']
            miEmpleado.oficio = fila['OFICIO']
            miEmpleado.salario = fila['SALARIO']
            miEmpleado.idDepartamento = fila['DEPT_NO']
            listaEmpleados.append(miEmpleado)
        miCursor.close();
        return listaEmpleados;
