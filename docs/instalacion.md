# Guía de Instalación

1. **Requisitos previos:** Tener Python 3.x instalado en el sistema.
2. **Entorno Virtual:**
   Se recomienda aislar las dependencias creando un entorno virtual en la raíz del proyecto:
   `python -m venv venv`
3. **Activación del entorno:**
   - Windows: `venv\Scripts\activate`
   - Mac/Linux: `source venv/bin/activate`
4. **Instalación de dependencias:**
   `pip install -r requirements.txt`
   *(Si marca error con email-validator, ejecutar: `pip install email-validator`)*
5. **Variables de entorno:**
   Crear un archivo `.env` en la raíz del proyecto basándose en el archivo `.env.example`.
6. **Ejecución:**
   Levantar el servidor localmente con el comando:
   `uvicorn main:app --reload`