# Software Jobs Dataset - Perfiles Pro

Este proyecto contiene herramientas para la extracción (scraping) y el procesamiento de perfiles y ofertas de trabajo de Ingeniería de Software. La información recopilada se normaliza y se guarda en conjuntos de datos (datasets) fáciles de consultar para análisis posteriores.

## 📁 Estructura del Proyecto

- `scraper/`: Carpeta con la lógica de extracción y procesamiento escrita en Python.
  - `getonboard_jobs.py`: Script principal para recolectar datos de ofertas de trabajo desde Get on Board.
  - `process_jobs.py`: Script de procesamiento para transformar, limpiar y consolidar los trabajos obtenidos.
  - `job.py`: Contiene los modelos y esquemas de datos del perfil de ingeniería de software.
- `data/`: Directorio local donde se almacenan los resultados de los scripts (como `jobs_sample.csv` y archivos JSON). Este directorio está vinculado a los contenedores mediante un volumen.
- `Dockerfile`: Construye la base del entorno en `python:3.11-slim`.
- `docker-compose.yml`: Permite la ejecución estandarizada de los scripts en contenedores asilados.
- `requirements.txt`: Archivo de dependencias del proyecto.

## 🌐 Consultas a la API (Get on Board)

El script principal de extracción (`getonboard_jobs.py`) consulta directamente la API pública buscando empleos para la categoría de programación. En la construcción de la URL se destaca el uso del siguiente parámetro:

* **`expand[]=tags`**: Por defecto, la API devuelve información superficial sobre los empleos, y los arreglos de datos como los *tags* o etiquetas (tecnologías, herramientas, lenguajes) suelen venir vacíos o resumidos. Al añadir `?expand[]=tags` a nuestras peticiones, obligamos a la API a devolver estos objetos de manera "expandida" e íntegra. Esto es crítico para este proyecto, ya que nos permite extraer textualmente cuáles son las habilidades específicas que requiere el puesto (ej: "Python", "Django", "Docker", "React") para mejorar la precisión de nuestro modelo de análisis de perfiles de software.

## 🛠️ Requisitos Previos

- [Docker](https://docs.docker.com/engine/install/)
- Docker Compose (suele venir incluido con Docker Desktop)

## 🚀 Cómo Ejecutar con Docker

Hemos definido servicios independientes dentro del archivo de composición para que puedas extraer y procesar información por separado.

### 1. Extraer Nuevos Trabajos (Obtención de Datos)
Para ejecutar el web scraper principal que se conecta y descarga ofertas:
```bash
docker compose up scraper_get_jobs
```
*Los datos brutos descagados se depositarán en la carpeta `./data/`.*

### 2. Procesamiento de Trabajos (Limpieza y Estructuración)
Una vez que tengas datos descargados, puedes procesarlos para darle su formato final ejecutando:
```bash
docker compose up process_jobs
```

### 3. Ejecutar ambos servicios
Si deseas iniciar ambos servicios al mismo tiempo (ejecución paralela/secuencial dependiendo de la lógica interna):
```bash
docker compose up
```

### 🧹 Limpieza y Reconstrucción
Si el programa se comportara de forma extraña por contenedores antiguos o si agregas paquetes a `requirements.txt`, utiliza los comandos de reconstrucción y limpieza:
```bash
# Limpiar contenedores huérfanos que puedan causar conflicto de nombre
docker compose down --remove-orphans

# Volver a compilar la imagen aplicando los nuevos cambios en requerimientos
docker compose up --build
```
