# Arquitectura del Sistema
El sistema utiliza un patrón arquitectónico en capas para asegurar la escalabilidad y separación de responsabilidades (Clean Architecture):

- **Models:** Entidades ORM (SQLAlchemy) aplicando herencia. Se utiliza Single Table Inheritance para Usuarios (Cliente/Admin) y Joined Table Inheritance para Productos (Perfumes).
- **Schemas:** Modelos Pydantic para validación estricta de datos de entrada y salida (I/O).
- **Repositories:** Abstracción de acceso a datos implementando el Patrón Repository para centralizar las consultas SQL.
- **Controllers/Routers:** Gestión de endpoints HTTP con FastAPI, encargados de recibir peticiones y devolver respuestas.
- **Services:** Lógica de negocio e integraciones de red externas (consumo de API con HTTPX).