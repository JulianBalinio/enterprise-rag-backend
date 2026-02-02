import os
from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import CharacterTextSplitter
from langchain_community.embeddings import SentenceTransformerEmbeddings
from langchain_community.vectorstores import Chroma

class KnowledgeService:
    def __init__(self):
        self.persist_directory = 'data/db_vectorial'
        self.embeddings = SentenceTransformerEmbeddings(model_name="all-MiniLM-L6-v2")
        self.vector_db = None

    def indexar_documento(self, ruta_txt):
        #Carga de documento/texto
        loader = TextLoader(ruta_txt, encoding='utf-8')
        documentos = loader.load()

        #Separar el texto en fragmentos(Chunks)
        text_splitter = CharacterTextSplitter(chunk_size=500, chunk_overlap=50)
        chunks = text_splitter.split_documents(documentos)

        # Creacion y persistencia en vectordb
        self.vector_db = Chroma.from_documents(
            documents=chunks,
            embedding=self.embeddings,
            persist_directory=self.persist_directory
        )
        print(f"Documento {ruta_txt} indexado y guardado en {self.persist_directory}")

    def buscar_similitud(self, consulta, k=4):
        # Busca los 'k' trozos de texto mas parecidos a la consulta
        if not self.vector_db:
            # Si la DB ya existe en disco solamente se carga
            self.vector_db = Chroma(persist_directory=self.persist_directory, embedding_function=self.embeddings)
        
        resultados = self.vector_db.similarity_search(consulta, k=k)
        return [doc.page_content for doc in resultados]