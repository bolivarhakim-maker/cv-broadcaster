# 🚀 CV Broadcaster

Sistema automatizado en Python para la postulación laboral persistente y cíclica. Envía correos personalizados con rotación de plantillas y adjunta tu currículum en PDF, gestionando el estado de los envíos a través de una base de datos SQLite.

## 🛠️ Arquitectura del Proyecto

El sistema está desacoplado en tres capas principales:
- **Capa de Datos (`database.py`):** Gestiona la persistencia y el estado de las empresas (`Pendiente` / `Enviado`) mediante SQLite.
- **Capa de Transmisión (`sender.py`):** Maneja la conexión SMTP segura con Gmail, el adjunto del CV y la selección aleatoria de plantillas para evitar filtros antispam.
- **Capa de Orquestación (`main.py`):** Controla el flujo de ejecución, las pausas de seguridad y los ciclos de prospección.

## 📂 Estructura de Directorios

```text
cv_broadcaster/
│
├── assets/                  # Documentos personales (CV en PDF)
├── data/                    # Base de datos SQLite (empresas.db)
├── src/                     # Núcleo lógico (database.py, sender.py)
├── templates/               # Plantillas de texto rotativas (email_body_X.txt)
├── .env                     # Credenciales privadas (No se sube a Git)
├── .gitignore               # Archivos excluidos del control de versiones
├── agregar.py               # Utilidad CLI para registrar empresas rápidamente
├── main.py                  # Script principal / Orquestador
└── requirements.txt         # Dependencias del proyecto