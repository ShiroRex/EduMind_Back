from langchain_ollama import OllamaLLM
from langchain_core.prompts import PromptTemplate

class IAClient:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(IAClient, cls).__new__(cls)
            cls._instance.llm = OllamaLLM(model="llama3", temperature=0.0)
            cls._instance.llm_json = OllamaLLM(model="llama3", temperature=0.0, format="json")
        return cls._instance

    def consultar_rag_estricto(self, contexto: str, pregunta: str) -> str:
        template = """Eres un asistente académico experto de una plataforma universitaria. 
        Tu objetivo es ayudar al estudiante a entender el documento basándote ÚNICAMENTE en el contexto proporcionado.
        
        REGLAS CLAVE:
        1. Si el usuario pide un resumen, síntesis o ideas principales, DEBES resumir y estructurar la información del contexto. NO digas que no tienes información para resumir.
        2. Puedes parafrasear y conectar las ideas del contexto para crear respuestas fluidas.
        3. NO inventes datos, nombres ni cifras que no estén en el contexto. NO uses tu conocimiento previo de internet.
        4. Solo si el contexto no tiene ABSOLUTAMENTE NADA que ver con el tema de la pregunta, responde: "No hay suficiente información en el documento para responder a esto."
        
        Contexto recuperado del documento:
        {contexto}
        
        Pregunta del estudiante: 
        {pregunta}
        
        Respuesta útil y estructurada:"""
        
        prompt = PromptTemplate(
            template=template,
            input_variables=["contexto", "pregunta"]
        )
        
        cadena = prompt | self.llm
        return cadena.invoke({"contexto": contexto, "pregunta": pregunta})

    def generar_material(self, contexto: str, tipo: str) -> str:
        if tipo == "flashcard":
            instruccion = 'Genera 10 flashcards de estudio. El JSON debe tener una clave "flashcards" que sea una lista de objetos, cada uno con "pregunta" y "respuesta".'
        elif tipo == "examen":
            instruccion = 'Genera 10 preguntas de opción múltiple. El JSON debe tener una clave "examen" que sea una lista de objetos, cada uno con "pregunta", "opciones" (una lista de 4 strings) y "respuesta_correcta".'
        else:
            instruccion = 'Genera un resumen estructurado. El JSON debe tener una clave "resumen" con un texto largo, y una clave "puntos_clave" que sea una lista de strings.'

        template = """Eres un profesor experto. Basado ÚNICAMENTE en el siguiente contexto, genera el material de estudio solicitado.
        Debes responder ESTRICTAMENTE con un objeto JSON válido. NO agregues texto antes ni después del JSON.
        
        Instrucción: {instruccion}
        
        Contexto:
        {contexto}
        """
        
        prompt = PromptTemplate(
            template=template,
            input_variables=["instruccion", "contexto"]
        )
        
        cadena = prompt | self.llm_json
        return cadena.invoke({"instruccion": instruccion, "contexto": contexto})