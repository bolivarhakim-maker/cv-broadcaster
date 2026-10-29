import sys
import sqlite3
import os

def registrar_empresa():
    """Permite registrar una nueva empresa y su vacante desde la línea de comandos."""
    # Validar que se pasen los argumentos correctos (Nombre, Correo, Puesto)
    if len(sys.argv) < 4:
        print("❌ ¡Faltan datos obligatorios!")
        print("💡 Uso correcto en la terminal:")
        print('python agregar.py "Nombre Empresa" "correo@empresa.com" "Puesto a Postular"')
        return

    nombre_empresa = sys.argv[1]
    correo = sys.argv[2]
    puesto = sys.argv[3]

    # Ruta absoluta segura hacia la base de datos dentro de la carpeta data/
    base_dir = os.path.dirname(__file__)
    db_path = os.path.join(base_dir, 'data', 'empresas.db')

    # Verificar si la base de datos existe
    if not os.path.exists(db_path):
        print("⚠️ Advertencia: La base de datos no ha sido inicializada. Ejecuta primero 'main.py' o 'database.py'.")
        return

    try:
        conexion = sqlite3.connect(db_path)
        cursor = conexion.cursor()

        # Insertar los datos con estado 'Pendiente' por defecto
        cursor.execute('''
            INSERT INTO empresas (nombre_empresa, correo, puesto, estado)
            VALUES (?, ?, ?, 'Pendiente')
        ''', (nombre_empresa, correo, puesto))

        conexion.commit()
        conexion.close()
        
        print(f"✅ ¡Éxito! Empresa '{nombre_empresa}' registrada correctamente.")
        print(f"   📧 Correo: {correo}")
        print(f"   💼 Puesto: {puesto}")
        print(f"   📌 Estado: Pendiente (Lista para el próximo ciclo)")

    except Exception as e:
        print(f"❌ Error crítico al guardar en la base de datos: {e}")

if __name__ == "__main__":
    registrar_empresa()