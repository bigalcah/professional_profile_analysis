import json
import csv
import os
from job import Job

def process_jobs():
    """Función principal para leer el JSON, crear objetos Job y exportar a CSV."""
    # Uso de rutas relativas con os.path para que funcione en cualquier sistema
    script_dir = os.path.dirname(os.path.abspath(__file__))
    input_path = os.path.join(script_dir, '..', 'data', 'jobs_raw.json')
    output_path = os.path.join(script_dir, '..', 'data', 'jobs_sample.csv')
    
    print(f"Abriendo el archivo {input_path}...")
    try:
        with open(input_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
    except FileNotFoundError:
        print("Error: No se encontró el archivo jobs_raw.json. Debes ejecutar getonboard_jobs.py primero.")
        return
        
    jobs_data = data.get("data", [])
    
    if not jobs_data:
        print("El archivo JSON no contenía datos de ofertas.")
        return
        
    # Crear la lista de objetos de la clase Job
    jobs = [Job(job_dict) for job_dict in jobs_data]
    
    # Exportar los objetos a CSV
    fields = list(jobs[0].to_dict().keys())
    
    # Escribimos los primeros 50 registros (al menos la muestra pedida)
    # Se puede quitar el [:50] para guardar todo el dataset completo
    sample_size = min(len(jobs), 50)
    
    with open(output_path, 'w', encoding='utf-8', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        
        for job in jobs[:sample_size]: 
            writer.writerow(job.to_dict())
            
    print(f"Dataset generado exitosamente con {sample_size} registros en: {output_path}")


if __name__ == '__main__':
    process_jobs()