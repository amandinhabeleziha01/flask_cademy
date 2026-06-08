from extensions import db

# Clase que representa la tabla 'curso' en la base de datos
class Curso(db.Curso.Model):
    __tablename__ = 'cursos'

    id_curso = db.Curso.Column(db.Integer, primary_key=True, autoincrement=True)
    nombre = db.Curso.Column(db.String(100), nullable=False)
    instructor = db.Curso.Column(db.String(100), nullable=False)
    duracion = db.Curso.Column(db.Float, nullable=False)

    def __repr__(self):
        return f"<Curso {self.nombre}>"