import os
import smtplib
import random
from email.message import EmailMessage
from dotenv import load_dotenv

# Cargamos las variables del archivo .env ubicado en la raíz del proyecto
load_dotenv(os.path.join(os.path.dirname(__file__), '..', '.env'))

EMAIL_USER = os.getenv('EMAIL_USER')
EMAIL_PASS = os.getenv('EMAIL_PASS')

def enviar_correo(destinatario, nombre_empresa, puesto):
    """Envía el correo electrónico con el CV en PDF adjunto usando una plantilla rotativa."""
    if not EMAIL_USER or not EMAIL_PASS:
        print("❌ Error: No se encontraron las credenciales en el archivo .env")
        return False

    try:
        # Configuración de los encabezados del mensaje
        msg = EmailMessage()
        msg['Subject'] = f"Postulación para la posición de {puesto} - Hakim Bolívar"
        msg['From'] = EMAIL_USER
        msg['To'] = destinatario

        # Directorio base y de plantillas
        base_dir = os.path.dirname(__file__)
        templates_dir = os.path.join(base_dir, '..', 'templates')
        
        # 1. Selección aleatoria de la plantilla (del 0 al 3)
        indice_plantilla = random.randint(0, 3)
        nombre_plantilla = f"email_body_{indice_plantilla}.txt"
        template_path = os.path.join(templates_dir, nombre_plantilla)

        # 2. Ruta hacia el PDF dentro de la carpeta assets
        pdf_path = os.path.join(base_dir, '..', 'assets', 'cv hakim bolivar porfecional (2).pdf')

        # 3. Leer y formatear la plantilla seleccionada
        if os.path.exists(template_path):
            with open(template_path, 'r', encoding='utf-8') as f:
                contenido = f.read()
        else:
            print(f"⚠️ Advertencia: No se encontró la plantilla {nombre_plantilla}. Usando respaldo por defecto.")
            template_path = os.path.join(templates_dir, 'email_body_0.txt')
            with open(template_path, 'r', encoding='utf-8') as f:
                contenido = f.read()
        
        cuerpo_mensaje = contenido.format(
            nombre_empresa=nombre_empresa,
            puesto=puesto
        )
        msg.set_content(cuerpo_mensaje)

        # 4. Adjuntar el currículum en PDF
        if os.path.exists(pdf_path):
            with open(pdf_path, 'rb') as f:
                file_data = f.read()
                file_name = os.path.basename(pdf_path)
            
            msg.add_attachment(file_data, maintype='application', subtype='pdf', filename=file_name)
        else:
            print(f"❌ Error crítico: No se encontró el archivo PDF en la ruta {pdf_path}")
            return False

        # 5. Conexión segura al servidor SMTP de Gmail (puerto 465)
        with smtplib.SMTP_SSL('smtp.gmail.com', 465) as smtp:
            smtp.login(EMAIL_USER, EMAIL_PASS)
            smtp.send_message(msg)
            
        print(f"✅ Correo enviado con éxito a {nombre_empresa} ({destinatario}) [Plantilla usada: {nombre_plantilla}]")
        return True

    except Exception as e:
        print(f"❌ Error al enviar el correo a {nombre_empresa}: {e}")
        return False