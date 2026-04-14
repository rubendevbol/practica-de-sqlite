# Gestión de Base de Datos con Python y SQLite3 🗄️

Este repositorio contiene un ejemplo práctico sobre cómo interactuar con bases de datos relacionales utilizando la librería nativa de Python `sqlite3`.

## 🛠️ Conceptos Fundamentales

Para trabajar con SQL en Python, manejamos dos objetos principales que representan el flujo de datos:

1.  **`conn` (Connection):** Representa la conexión física con el archivo de la base de datos (`instituto.db`). Es el responsable de abrir el archivo, cerrar la sesión y confirmar los cambios (commit).
2.  **`cursor`:** Es el objeto que ejecuta las sentencias SQL y recorre los resultados. Imaginalo como un puntero que va fila por fila leyendo la información que le pediste a la base de datos.

---

## 🏗️ Estructura de la Base de Datos

El código crea un sistema de **Instituto** con tres tablas relacionadas:

* **Cursos:** Almacena la descripción y duración.
* **Estudiantes:** Datos personales de los alumnos.
* **Inscripciones:** Tabla intermedia que conecta un estudiante con un curso mediante llaves foráneas (`FOREIGN KEY`).

---

## 🚀 Guía de Uso del Código

### 1. Importación y Conexión
```python
import sqlite3 as sql

# Se conecta al archivo. Si no existe, se crea automáticamente.
conn = sql.connect("instituto.db")