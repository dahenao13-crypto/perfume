# Base de Datos y Persistencia

El sistema utiliza "SQLite" como motor de base de datos relacional, ideal para entornos de desarrollo y pruebas académicas.

La interacción con la base de datos se realiza a través de "SQLAlchemy ORM", lo que permite manejar las tablas como objetos de Python (Programación Orientada a Objetos).

## Estructura de Tablas:
1. users: Almacena la información de los usuarios. Utiliza una columna "type" para manejar la herencia (Diferenciando entre Clientes y Administradores en la misma tabla).
2. products: Tabla padre que almacena los datos generales (nombre, marca, precio).
3. perfumes: Tabla hija vinculada a "products" por llave foránea (Joined Table), que almacena los datos específicos de la fragancia (notas de salida, corazón, fondo y género).