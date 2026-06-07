from fastapi import APIRouter, UploadFile, File
import PyPDF2
import io
import re
from langchain_chroma import Chroma
from langchain_ollama import OllamaEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter

router = APIRouter()

# 1. Configuración de la Base de Datos Vectorial
CHROMA_PATH = "chroma_db"
# Usamos el modelo nomic-embed-text para embeddings
embeddings = OllamaEmbeddings(model="nomic-embed-text") 
vector_store = Chroma(persist_directory=CHROMA_PATH, embedding_function=embeddings)

def limpiar_texto(texto: str) -> str:
    """Elimina caracteres no imprimibles y normaliza espacios."""
    texto = re.sub(r'[^\w\s.,!?:;áéíóúÁÉÍÓÚñÑ-]', '', texto)
    texto = re.sub(r'\s+', ' ', texto)
    return texto.strip()

@router.post("/subir")
async def subir_pdf(file: UploadFile = File(...)):
    try:
        contenido = await file.read()
        texto_crudo = ""
        
        # Extracción de texto según el tipo de archivo
        if file.filename.endswith(".pdf"):
            pdf_reader = PyPDF2.PdfReader(io.BytesIO(contenido))
            for page in pdf_reader.pages:
                texto_pag = page.extract_text()
                if texto_pag:
                    texto_crudo += texto_pag + "\n"
        else:
            texto_crudo = contenido.decode("utf-8", errors="ignore")
            
        texto_limpio = limpiar_texto(texto_crudo)
        
        # --- NUEVA VALIDACIÓN (Blindaje contra archivos vacíos) ---
        if not texto_limpio or len(texto_limpio) < 20:
            return {"error": "El documento no contiene texto legible o es demasiado corto. Sube un PDF con texto real."}
            
        # 2. Dividimos el texto en "Chunks" (fragmentos)
        text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=1000, 
            chunk_overlap=150 
        )
        chunks = text_splitter.split_text(texto_limpio)
        
        # 3. Añadimos metadatos 
        metadatas = [{"id_documento": 1} for _ in chunks]
        
        # 4. Guardamos en ChromaDB de forma persistente
        vector_store.add_texts(texts=chunks, metadatas=metadatas)
        
        return {"id_documento_sqlite": 1, "mensaje": "Subido y vectorizado en ChromaDB"}
    
    except Exception as e:
        print(f"Error al procesar: {e}")
        return {"error": str(e)}