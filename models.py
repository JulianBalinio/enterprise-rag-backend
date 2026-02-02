from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class PreguntaDB(db.Model):
    __tablename__ = 'preguntas'
    
    id = db.Column(db.Integer, primary_key=True)
    usuario_id = db.Column(db.Integer, nullable=False)
    mensaje = db.Column(db.Text, nullable=False) # Text en vez de String para textos largos
    respuesta_ia = db.Column(db.Text, nullable=True) 
    fecha = db.Column(db.DateTime, server_default=db.func.now()) 

    def __repr__(self):
        return f'<Pregunta {self.id}: {self.mensaje[:20]}...>'