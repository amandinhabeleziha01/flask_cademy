from extensions import db
from models import Curso

# -------------------------------
# Función para obtener todos los cursos
# -------------------------------
def obtener_todos():
    """
    Retorna una lista con todos los cursos en la base de datos.
    """
    return Curso.query.all()

# -------------------------------
# Función para agregar un curso
# -------------------------------
def agregar_curso(nombre, instructor, duracion):
    """
    Crea un nuevo curso y lo agrega a la base de datos.
    """
    curso = Curso(nombre=nombre, instructor=instructor, duracion=duracion)
    db.session.add(curso)
    db.session.commit()
    return curso

# -------------------------------
# Función para obtener un curso por id
# -------------------------------
def obtener_por_id(id_curso):
    """
    Retorna un curso según su id.
    """
    return Curso.query.get(id_curso)

# -------------------------------
# Función para editar un curso
# -------------------------------
def editar_curso(id_curso, nombre, instructor, duracion):
    """
    Actualiza los datos de un curso existente.
    """
    curso = Curso.query.get(id_curso)
    if curso:
        curso.nombre = nombre
        curso.instructor = instructor
        curso.duracion = duracion
        db.session.commit()
    return curso

# -------------------------------
# Función para eliminar un curso
# -------------------------------
def eliminar_curso(id_curso):
    """
    Elimina un curso de la base de datos.
    """
    curso = Curso.query.get(id_curso)
    if curso:
        db.session.delete(curso)
        db.session.commit()
    return curso