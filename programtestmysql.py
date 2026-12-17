from models.departamento import Departamento
import pymysql

miConnection = pymysql.connect(host='localhost', port=3307, user='root', password='mysql', database='hospital');

print(f"conectado a mysql");

listaDepartamentos = [];
miCursor = miConnection.cursor();
miSql = "select * from DEPT order by 1";
miCursor.execute(miSql);

for numero,nombre,localidad in miCursor:
    miDepartamento = Departamento();
    miDepartamento.numero = numero;
    miDepartamento.nombre = nombre;
    miDepartamento.localidad = localidad;
    listaDepartamentos.append(miDepartamento);
miCursor.close();

for dpto in listaDepartamentos:
    print(f" · Numero: {dpto.numero} - Nombre: {dpto.nombre} - Localidad: {dpto.localidad}");