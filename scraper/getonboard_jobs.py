import requests
import json
import os

api_url = "https://www.getonbrd.com/api/v0"

headers = {
    "User-Agent": "Mozilla/5.0",
    "Accept": "application/json"
}

response = requests.get(api_url+"/search/jobs?country_code=CL&page=1&per_page=120", headers=headers)
response1 = requests.get(api_url+"/search/jobs?expand[]=tags&expand[]=company&expand[]=modality&expand[]=seniority&country_code=CL&page=1&per_page=120", headers=headers)


# 2. Verificar que la petición fue exitosa
if response1.status_code == 200:
    # 3. Convertir respuesta a diccionario Python
    print(response1.status_code)
    data = response1.json() 
    
    # 4. Guardar datos en un archivo JSON
    # Usamos os.path para crear una ruta absoluta y evitar el FileNotFoundError
    script_dir = os.path.dirname(os.path.abspath(__file__))
    output_path = os.path.join(script_dir, '..', 'data', 'jobs_raw.json')
    
    with open(output_path, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=4)
    print(f"Archivo guardado exitosamente en: {output_path}")
else:
    print("Error en la petición")


print(response.json())