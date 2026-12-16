import oracledb

from models.departamento import Departamento

class ServiceDepartamentos:
    def __init__(self):
        self.miConnection = oracledb.connect(user="system", password="oracle", dsn="localhost/xe");

    def saludo(self):
        return "\nBienvenido al servicio CRUD de departamentos";

    def eliminarDepartamento(self, idDepartamento):
        miCursor = self.miConnection.cursor();
        miCursor = self.miConnection.cursor();
        miSql = "delete from dept where dept_no = :param1";
        miCursor.execute(miSql, (idDepartamento,));
        registros = miCursor.rowcount;
        self.miConnection.commit();
        miCursor.close();
        return registros;

    def insertarDepartamento(self, idDepartamento, nombre, localidad):
        miCursor = self.miConnection.cursor();
        miSql = "insert into dept values(:param1, :param2, :param3)";
        miCursor.execute(miSql, (idDepartamento, nombre, localidad,));
        registros = miCursor.rowcount;
        self.miConnection.commit();
        miCursor.close();
        return registros;

    def modificarDepartamento(self, idDepartamento, nombre, localidad):
        miCursor = self.miConnection.cursor();
        miSql = "update dept set dnombre = :param1, loc = :param2 where dept_no = :param3";
        miCursor.execute(miSql, (nombre, localidad,idDepartamento,));
        registros = miCursor.rowcount;
        self.miConnection.commit();
        miCursor.close();
        return registros;

    def todosDepartamentos(self):
        listaDepartamentos = [];
        miCursor = self.miConnection.cursor();
        miSql = "select * from dept order by 1";
        miCursor.execute(miSql);
        for numero,nombre,localidad in miCursor:
            miDepartamento = Departamento();
            miDepartamento.numero = numero;
            miDepartamento.nombre = nombre;
            miDepartamento.localidad = localidad;
            listaDepartamentos.append(miDepartamento);
        miCursor.close();
        return listaDepartamentos;

    def unDepartamento(self, idDepartamento):
        miDepartamento = Departamento();
        miCursor = self.miConnection.cursor();
        miSql = "select * from dept where dept_no = :param1";
        miCursor.execute(miSql, (idDepartamento,));
        miRow = miCursor.fetchone();
        miDepartamento.numero = miRow[0];
        miDepartamento.nombre = miRow[1];
        miDepartamento.localidad = miRow[2];
        miCursor.close();
        return miDepartamento;
