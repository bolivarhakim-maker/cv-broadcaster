import sqlite3
import os

# Definimos la ruta de la base de datos dentro de la carpeta 'data/' apuntando a la raíz
DB_PATH = os.path.join(os.path.dirname(__file__), '..', 'data', 'empresas.db')

def conectar_db():
    """Establece y retorna la conexión con la base de datos SQLite."""
    conn = sqlite3.connect(DB_PATH)
    return conn

def inicializar_base_datos():
    """Crea la tabla 'empresas' si todavía no existe con todos sus campos clave."""
    conn = conectar_db()
    cursor = conn.cursor()
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS empresas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre_empresa TEXT NOT NULL,
            correo TEXT NOT NULL,
            puesto TEXT NOT NULL,
            estado TEXT DEFAULT 'Pendiente',
            fecha_envio TIMESTAMP
        )
    ''')
    
    conn.commit()
    conn.close()
    print("Base de datos y tabla 'empresas' listas con éxito.")

if __name__ == '__main__':
    # Si ejecutas este archivo directamente, inicializa la BD
    inicializar_base_datos()