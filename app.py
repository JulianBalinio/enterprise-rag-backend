import os
from flask import Flask, jsonify, request
from dotenv import load_dotenv
from models import db, PreguntaDB
from schemas import PreguntaUser
from services.chat_service import ChatService
from services.knowledge_service import KnowledgeService

load_dotenv()

app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = os.getenv(
    'DATABASE_URL', 'sqlite:///proyecto.db')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)

with app.app_context():
    db.create_all()
    # Inicializacion RAG e IA
    knowledge_service = KnowledgeService()

    # Solo se indexa si NO existe la carpeta de la DB
    if not os.path.exists("data/db_vectorial") and os.path.exists("data/info.txt"):
        print("Creando índice...")
        knowledge_service.indexar_documento("data/info.txt")
    else:
        print("Base de datos vectorial ya existente. Omitiendo re-indexado.")

    chat_service = ChatService(knowledge_service)


@app.route('/preguntar', methods=['POST'])
def recibir_pregunta():
    data = request.get_json()
    try:
        schema = PreguntaUser(**data)
        respuesta_ia = chat_service.procesar_mensaje(schema.mensaje)

        # Persistencia (Pregunta Y Respuesta)
        nueva_interaccion = PreguntaDB(
            usuario_id=schema.usuario_id,
            mensaje=schema.mensaje,
            respuesta_ia=respuesta_ia
        )
        db.session.add(nueva_interaccion)
        db.session.commit()

        return jsonify({
            "respuesta": respuesta_ia,
            "status": "guardado_en_postgres"
        }), 200

    except Exception as e:
        db.session.rollback()  # Si falla, se deshacen cambios para no trabar la DB
        return jsonify({"Error": str(e)}), 400


if __name__ == '__main__':
    app.run(debug=True)
