# app/services/rag_service.py
class RAGService:
    def buscar_contexto(self, pregunta: str, id_documento: int):
        # Aquí iría tu lógica de ChromaDB.
        # Por ahora, simulamos una respuesta para probar la conexión
        return "Este es un fragmento simulado del PDF para probar que la IA recibe contexto."

    def obtener_contexto_completo(self, id_documento: int):
        return "Texto completo del documento para generar resúmenes..."