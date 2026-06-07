from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from app.core.ia_client import IAClient
from langchain_chroma import Chroma
from langchain_ollama import OllamaEmbeddings

class PreguntaDocumento(BaseModel):
    pregunta: str
    id_documento: int

router = APIRouter()
ia_client = IAClient()

# 1. Conexión a ChromaDB usando el modelo correcto de embeddings
CHROMA_PATH = "chroma_db"
embeddings = OllamaEmbeddings(model="nomic-embed-text") 
vector_store = Chroma(persist_directory=CHROMA_PATH, embedding_function=embeddings)

@router.post("/pregunta")
def chat_pdf(data: PreguntaDocumento):
    try:
        # 2. Búsqueda de Similitud en la base de datos
        resultados = vector_store.similarity_search(
            query=data.pregunta,
            k=5, # <-- AUMENTADO A 5: Traemos los 5 mejores fragmentos para resúmenes
            filter={"id_documento": data.id_documento}
        )
        
        if not resultados:
            raise HTTPException(
                status_code=404, 
                detail="No se encontró información en la base de datos para este documento."
            )

        # 3. Unimos los fragmentos y los enviamos al cerebro de la IA
        contexto_recuperado = "\n\n".join([doc.page_content for doc in resultados])
        respuesta = ia_client.consultar_rag_estricto(contexto_recuperado, data.pregunta)
        
        return {"respuesta_ia": respuesta}
    
    except HTTPException:
        raise
    except Exception as e:
        print(f"Error técnico en ia.py: {e}")
        raise HTTPException(status_code=500, detail="Error interno del servidor al consultar la IA.")