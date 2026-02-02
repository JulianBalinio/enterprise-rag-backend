AI Tech Assistant Backend
API RESTful que implementa un sistema de RAG (Retrieval-Augmented Generation) para responder consultas técnicas basándose en documentación privada. Utiliza Llama 3 corriendo localmente para inferencia y ChromaDB para búsqueda semántica.

Tecnologías_
Core: Python 3.10+, Flask.

IA & NLP: Ollama (Llama 3), LangChain, Sentence-Transformers.

Bases de Datos:
Vectorial: ChromaDB (Persistencia de embeddings).

Relacional: PostgreSQL (Historial de chat y auditoría).

Calidad de Código: Pydantic (Validación), SQLAlchemy (ORM), Inyección de Dependencias.

Arquitectura:
El proyecto sigue un patrón de Capas (Layered Architecture):

Controller Layer: Manejo de rutas HTTP y respuestas JSON.

Service Layer: Lógica de negocio (ChatService, KnowledgeService).

Repository/Model Layer: Abstracción de base de datos.

Instalación:
1. Clonar el repositorio.

2. Crear entorno virtual: python -m venv .venv

3. Instalar dependencias: pip install -r requirements.txt

4. Configurar .env con las credenciales de DB.

5. Ejecutar: python app.py