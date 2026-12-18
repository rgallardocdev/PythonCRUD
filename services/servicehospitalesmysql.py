import pymysql
from models.hospital import Hospital

class ServiceHospitales:
    def __init__(self):
        self.miConnection = pymysql.connect(host='localhost', port=3307, user='root', password='mysql', database='hospital');

    def saludo(self):
        return "\nBienvenido al servicio CRUD de Hospitales";

    def eliminarHospital(self, hospitalCOD):
        miCursor = self.miConnection.cursor();
        miSql = "delete from HOSPITAL where hospital_cod = %s";
        miCursor.execute(miSql,(hospitalCOD,));
        registros = miCursor.rowcount;
        self.miConnection.commit();
        miCursor.close();
        return registros;

    def insertarHospital(self, hospital_cod, nombre, direccion, telefono, num_cama):
        miCursor = self.miConnection.cursor();
        miSql = "insert into HOSPITAL values(%s, %s, %s, %s, %s)";
        miCursor.execute(miSql, (hospital_cod, nombre, direccion, telefono, num_cama));
        registros = miCursor.rowcount;
        self.miConnection.commit();
        miCursor.close();
        return registros;

    def modificarHospital(self, hospital_cod, nombre, direccion, telefono, num_cama):
        miCursor = self.miConnection.cursor();
        miSql = "update HOSPITAL set nombre = %s, direccion = %s, telefono = %s, num_cama = %s where hospital_cod = %s";
        miCursor.execute(miSql, (nombre, direccion, telefono, num_cama, hospital_cod));
        registros = miCursor.rowcount;
        miCursor.close();
        return registros;

    def buscarTodos(self):
        miCursor = self.miConnection.cursor();
        miSql = "select * from HOSPITAL order by 1";
        miCursor.execute(miSql);
        listaHospitales = [];

        columnas = [col[0] for col in miCursor.description]
        for registro in miCursor:
            fila = dict(zip(columnas, registro))
            miHospital = Hospital();
            miHospital.hospital_cod = int(fila['HOSPITAL_COD']);
            miHospital.nombre = fila['NOMBRE'];
            miHospital.direccion = fila['DIRECCION'];
            miHospital.telefono = fila['TELEFONO'];
            miHospital.num_cama = int(fila['NUM_CAMA']);
            listaHospitales.append(miHospital);
        miCursor.close();
        return listaHospitales;

    def buscarUn(self, hospitalCOD):
        miCursor = self.miConnection.cursor()
        miSql = "SELECT * FROM HOSPITAL WHERE hospital_cod = %s"
        miCursor.execute(miSql, (hospitalCOD,))
        registro = miCursor.fetchone()

        if registro:
            columnas = [col[0].upper() for col in miCursor.description]
            fila = dict(zip(columnas, registro))
            miCursor.close()
            
            miHospital = Hospital()
            miHospital.hospital_cod = int(fila['HOSPITAL_COD'])
            miHospital.nombre = fila['NOMBRE']
            miHospital.direccion = fila['DIRECCION']
            miHospital.telefono = fila['TELEFONO']
            miHospital.num_cama = int(fila['NUM_CAMA'])
            return miHospital

        miCursor.close()
        return None