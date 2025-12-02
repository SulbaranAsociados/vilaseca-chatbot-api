from fastapi import FastAPI
from pydantic import BaseModel
import uvicorn
import os

# Importamos la función lógica desde tu script generador
from sql_generator import get_sql_from_text

# Creamos la instancia de la aplicación FastAPI
app = FastAPI(
    title="Chatbot Text-to-SQL API",
    description="Una API para convertir preguntas en lenguaje natural a consultas SQL.",
    version="1.0.0",
)

# Definimos un modelo para los datos de entrada de la petición.
class QueryRequest(BaseModel):
    query: str

# Definimos un modelo para la respuesta
class SQLResponse(BaseModel):
    sql_query: str
    error: str | None = None

@app.get("/", summary="Endpoint de estado")
def read_root():
    """Endpoint de estado para verificar que la API está funcionando."""
    return {"status": "Text-to-SQL API is running"}

@app.post("/generate-sql", response_model=SQLResponse, summary="Genera una consulta SQL desde texto")
async def generate_sql_endpoint(request: QueryRequest):
    """
    Recibe una pregunta de usuario y la convierte en una consulta SQL.
    """
    print(f"API: Recibida petición para generar SQL para la consulta: '{request.query}'")
    
    # Llama a la función que contiene la lógica del LLM
    sql_query = get_sql_from_text(request.query)
    
    if sql_query.startswith("ERROR"):
        print(f"API: Error al generar SQL: {sql_query}")
        return {"sql_query": "", "error": sql_query}
    
    print(f"API: SQL generado exitosamente: {sql_query}")
    return {"sql_query": sql_query, "error": None}

# Esta sección permite ejecutar el servidor directamente para pruebas locales.
if __name__ == "__main__":
    # Cargar variables de entorno desde un archivo .env para pruebas locales (opcional)
    # from dotenv import load_dotenv
    # load_dotenv()
    print("Iniciando servidor API en modo de desarrollo local...")
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
