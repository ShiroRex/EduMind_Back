const API_URL = "http://127.0.0.1:8000";

export const apiService = {
  // Login: Conecta con /usuario/login
  login: async (datos) => {
    const res = await fetch(`${API_URL}/usuario/login`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(datos),
    });
    return res.json();
  },

  // Subir PDF: Conecta con /documentos/subir
  subirDocumento: async (archivo) => {
    const formData = new FormData();
    formData.append("file", archivo);
    const res = await fetch(`${API_URL}/documentos/subir`, {
      method: "POST",
      body: formData,
    });
    return res.json();
  },

  // Chat con PDF: Conecta con /ia/chat_pdf
  enviarMensajeIA: async (pregunta, id_documento) => {
    try {
      const response = await fetch(`${API_URL}/ia/chat_pdf`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ 
          pregunta: pregunta,
          id_documento: id_documento 
        })
      });

      if (!response.ok) {
        throw new Error("Error al obtener respuesta del motor RAG.");
      }
      return await response.json();
    } catch (error) {
      console.error("Error en Chat IA:", error);
      throw error;
    }
  }
};