import sqlite3 as sql

conn = sql.connect("instituto.db")

conn.execute(
	"""CREATE TABLE IF NOT EXISTS cursos(
	    id INTEGER PRIMARY KEY,
        descripcion TEXT NOT NULL,
        horas INTEGER
    )"""
)

conn.execute(
	"""CREATE TABLE IF NOT EXISTS estudiantes(
	    id INTEGER PRIMARY KEY,
        nombres TEXT NOT NULL,
        apellidos TEXT NOT NULL,
        fecha_nacimiento DATE NOT NULL
    )"""
)

conn.execute(
	"""CREATE TABLE IF NOT EXISTS inscripciones(
	    id INTEGER PRIMARY KEY,
        fecha TEXT NOT NULL,
        curso_id INTEGER NOT NULL,
        estudiante_id INTEGER NOT NULL,
        FOREIGN KEY (curso_id) REFERENCES cursos(id),       
        FOREIGN KEY (estudiante_id) REFERENCES estudiantes(id)      
    )"""
)


# conn.execute(
# 	"""
# 	INSERT INTO cursos (descripcion, horas)
# 	VALUES ('Python de Cero a Experto',40)
# 	"""
 
# )

# conn.execute(
# 	"""
# 	INSERT INTO estudiantes (nombres,apellidos,fecha_nacimiento)
# 	VALUES ('Ruben Angel','Kantuta Copa','2005-01-23')
# 	"""
 
# )
# conn.execute(
# 	"""
# 	DELETE FROM cursos
# 	WHERE id = 3
#     """

# )

conn.execute(
	"""
	INSERT INTO inscripciones (fecha, curso_id, estudiante_id)
	VALUES ('2024-10-31',1,1)
	"""
 
)

conn.execute(
	"""
	INSERT INTO inscripciones (fecha, curso_id, estudiante_id)
	VALUES ('2024-10-31',1,2)
	"""
 
)

conn.commit()

print("*"*20,'CURSOS','*'*20)
cursor = conn.execute("SELECT * FROM cursos")

for row in cursor:
    print(row)

print("*"*20,'ESTUDIANTES','*'*20)
    
cursor = conn.execute("SELECT * FROM estudiantes")

for row in cursor:
    print(row)
    
    
print("*"*20,'INSCRIPCIONES','*'*20)
    
cursor = conn.execute("SELECT * FROM inscripciones")

for row in cursor:
    print(row)