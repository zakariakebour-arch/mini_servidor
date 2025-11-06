from flask import Flask,render_template,request,redirect,url_for
import mysql.connector


aplicacion = Flask(__name__)

def obtener_conexion():
    return mysql.connector.connect(
        host="localhost",
        user="prueba",
        password="zakaria",
        database="formulario"
    )

def crear_tabla():
    conexion = obtener_conexion()
    cursor = conexion.cursor()
    
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS cliente(
            identidicador INT AUTO_INCREMENT PRIMARY KEY,
            nombre VARCHAR(255),
            edad INT,
            correo VARCHAR(255),
            plaza VARCHAR(255)
        );
    """)
    
@aplicacion.route("/")
def principal():
    return render_template("index.html")

@aplicacion.route("/guardar",methods=['POST'])
def recibir_guardar():
    conexion = obtener_conexion()
    cursor = conexion.cursor()
    
    nombre = request.form['nombre']
    edad = request.form['edad']
    correo = request.form['correo']
    plaza = request.form['plaza']
    
    cursor.execute("""
        INSERT INTO cliente VALUES(
            NULL,
            %s,%s,%s,%s
        )           
    """,(nombre,edad,correo,plaza))
    conexion.commit()
    return redirect(url_for('mostrar'))

@aplicacion.route("/mostrar")
def mostrar():
    conexion = obtener_conexion()
    cursor = conexion.cursor()
    
    cursor.execute("SELECT * FROM cliente")
    
    informacion = cursor.fetchall()
    cursor.close()
    
    return render_template("lista.html",cliente=informacion)

if __name__ == '__main__':
    try:
        conexion = obtener_conexion()
        aplicacion.run(debug=True)
        crear_tabla()
    finally:
        conexion.close()