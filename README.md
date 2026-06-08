# Instalación
1. Clonar el repositorio.
2. Crear un entorno virtual: `python -m venv venv`
3. Activar el entorno:
   - Windows: `venv\Scripts\activate`
4. Instalar dependencias: `pip install -r requirements.txt`

## Ejecución
Inicia el servidor de desarrollo:
```bash
uvicorn main:app --reload