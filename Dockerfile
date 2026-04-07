FROM python:3.11-slim

# Establecer el directorio de trabajo
WORKDIR /app

# Copiar el archivo de requerimientos e instalar dependencias
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copiar el resto del código
COPY . .

# Ejecutar el scraper por defecto (puedes cambiar esto según lo que necesites)
CMD ["python", "scraper/getonboard_jobs.py"]
