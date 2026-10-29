import os
import time
from dotenv import load_dotenv
from src.database import inicializar_base_datos, obtener_empresas_pendientes, actualizar_estado_envio
from src.sender import enviar_correo

# Cargar las variables secretas del archivo .env
load_dotenv()

def main():
    print("🚀 Iniciando el sistema CV Broadcaster...")
    
    # 1. Asegurar que la base de datos y la tabla existan
    inicializar_base_datos()
    
    # 2. Obtener la lista de empresas que tienen estado 'Pendiente'
    empresas = obtener_empresas_pendientes()
    
    if not empresas:
        print("📭 No hay empresas pendientes por contactar en la base de datos.")
        return
    
    print(f"📊 Se encontraron {len(empresas)} empresas pendientes en este ciclo.")
    
    # 3. Recorrer cada empresa y procesar el envío
    for empresa in empresas:
        id_empresa, nombre_empresa, email_empresa, puesto_empresa = empresa
        print(f"\n⏳ Procesando a: {nombre_empresa} ({email_empresa}) para el puesto de {puesto_empresa}...")
        
        # Llamar a la función de envío de sender.py
        exito = enviar_correo(
            destinatario=email_empresa,
            nombre_empresa=nombre_empresa,
            puesto=puesto_empresa
        )
        
        if exito:
            # Si se envió con éxito, actualizamos el estado en la BD a 'Enviado'
            actualizar_estado_envio(id_empresa, "Enviado")
            print(f"✅ ¡Correo enviado y estado actualizado para {nombre_empresa}!")
        else:
            print(f"❌ Hubo un fallo al enviar el correo a {nombre_empresa}. Se mantendrá pendiente para el siguiente intento.")
        
        # Pausa de seguridad de 10 segundos entre cada correo individual
        # para evitar comportamientos de bot agresivo ante los servidores de Google.
        time.sleep(10)

    print("\n🎉 ¡Proceso de envío del lote finalizado con éxito!")

if __name__ == "__main__":
    main()