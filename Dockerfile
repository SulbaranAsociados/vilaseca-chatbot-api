# Usa una imagen oficial de Python como base
FROM python:3.12-slim

# Establece el directorio de trabajo dentro del contenedor
WORKDIR /app

# Copia primero el archivo de requerimientos para aprovechar el caché de capas de Docker
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copia todos los archivos de la aplicación de la API al contenedor
# Esto incluirá main.py y sql_generator.py
COPY . .

# Expone el puerto en el que se ejecutará la API dentro del contenedor.
EXPOSE 80

# Comando para iniciar el servidor de API con Uvicorn.
#
# NOTA IMPORTANTE: Asegúrate de configurar la siguiente variable de entorno en Easypanel:
# - OPENAI_API_KEY
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "80"]