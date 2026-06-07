from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from app.core.ia_client import IAClient
from langchain_chroma import Chroma
from langchain_ollama import OllamaEmbeddings

# 1. Definimos el router y el cliente
router = APIRouter()
ia_client = IAClient()

# 2. Conectamos la base de datos vectorial (Igual que en ia.py)
CHROMA_PATH = "chroma_db"
embeddings = OllamaEmbeddings(model="nomic-embed-text")
vector_store = Chroma(persist_directory=CHROMA_PATH, embedding_function=embeddings)

class SolicitudMaterial(BaseModel):
    id_documento: int
    tipo: str 

@router.post("/generar")
def generar_material_estudio(data: SolicitudMaterial):
    try:
        # 3. Buscamos fragmentos del documento en ChromaDB. 
        # Usamos palabras clave genéricas para extraer los temas más importantes.
        resultados = vector_store.similarity_search(
            query="conceptos clave resumen principales definiciones", 
            k=8, # Traemos 8 fragmentos para que tenga mucha información para el examen
            filter={"id_documento": data.id_documento}
        )
        
        if not resultados:
            raise HTTPException(
                status_code=404, 
                detail="No se encontró contenido en la base de datos para este documento."
            )

        # 4. Unimos todo el texto real del PDF
        contexto_real = "\n\n".join([doc.page_content for doc in resultados])

        # 5. ¡Ahora sí! Le mandamos el texto de tu PDF a Ollama
        respuesta_json = ia_client.generar_material(contexto_real, data.tipo)
        
        return respuesta_json
        
    except HTTPException:
        raise
    except Exception as e:
        print(f"Error técnico en material.py: {e}")
        raise HTTPException(status_code=500, detail="Error interno al generar el material.")