import ollama


class ChatService:
    def __init__(self, knowledge_service):
        self.model = "llama3"
        self.ks = knowledge_service

    def procesar_mensaje(self, mensaje_usuario):
        try:
            # Recuperacion (Retrieval): Busco en el .txt lo relevante
            contexto = self.ks.buscar_similitud(mensaje_usuario)

            # Aumentacion(Augmentation): Armo el prompt con la data del archivo
            prompt_con_contexto = f"""
            Sos un asistente técnico experto. 
            Usá ÚNICAMENTE la siguiente información de contexto para responder:
            
            ---
            CONTEXTO RECUPERADO:
            {contexto}
            ---
            
            PREGUNTA DEL USUARIO: {mensaje_usuario}
            
            Si la respuesta no está en el contexto, decí "No tengo esa información en mis registros".
            """

            # Generacion(Generation): Pido a Ollama que redacte
            response = ollama.chat(model=self.model, messages=[
                {'role': 'user', 'content': prompt_con_contexto},
            ])

            return response['message']['content']

        except Exception as e:
            return f"Error en el servicio de chat: {str(e)}"
