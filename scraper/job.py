import re

class Job:
    """Clase para modelar y limpiar los datos de una oferta de empleo de Get on Board."""
    
    def __init__(self, raw_data):
        self.raw_data = raw_data
        self.job_id = raw_data.get("id")
        attributes = raw_data.get("attributes", {})
        
        self.title = attributes.get("title")
        self.category = attributes.get("category_name")
        self.applications_count = attributes.get("applications_count")
        
        # Geolocalización y modalidad
        self.is_remote = attributes.get("remote")
        self.remote_modality = attributes.get("remote_modality")
        countries = attributes.get("countries", [])
        self.countries_allowed = ", ".join(countries) if countries else ""
        
        self.language = attributes.get("lang")
        
        # Compensación y beneficios
        self.min_salary = attributes.get("min_salary")
        self.max_salary = attributes.get("max_salary")
        perks = attributes.get("perks", [])
        self.perks = ", ".join(perks) if perks else ""
        
        # Metadatos que vienen como diccionarios anidados
        company = attributes.get("company", {}).get("data", {})
        self.company_id = company.get("id") if company else None
        self.company_name = company.get("attributes", {}).get("name") if company else None
        
        seniority = attributes.get("seniority", {}).get("data", {})
        self.seniority_id = seniority.get("id") if seniority else None
        self.seniority_name = seniority.get("attributes", {}).get("name") if seniority else None
        
        modality = attributes.get("modality", {}).get("data", {})
        self.modality_id = modality.get("id") if modality else None
        self.modality_name = modality.get("attributes", {}).get("name") if modality else None
        
        tags_data = attributes.get("tags", {}).get("data", [])
        self.tags = ", ".join([tag.get("attributes", {}).get("name", "") for tag in tags_data if tag.get("attributes")])

        # Limpieza de textos en HTML (Requirements, functions, etc)
        description = attributes.get("description") or ""
        desirable = attributes.get("desirable") or ""
        functions = attributes.get("functions") or ""
        
        # Concatenamos la descripción general y lo deseable para tener los requisitos completos
        self.requirements_text = self._clean_html(f"{description} {desirable}")
        self.functions_text = self._clean_html(functions)

    def _clean_html(self, html_text):
        """Elimina etiquetas HTML y espacios en blanco excesivos."""
        if not html_text:
            return ""
        # Eliminar las etiquetas HTML 
        text_no_tags = re.sub(r'<[^>]+>', ' ', html_text)
        # Limpiar saltos de línea y múltiples espacios por un solo espacio
        clean_text = re.sub(r'\s+', ' ', text_no_tags).strip()
        return clean_text
    
    def to_dict(self):
        """Convierte los atributos de la instancia a un diccionario para exportar."""
        return {
            "job_id": self.job_id,
            "title": self.title,
            "category": self.category,
            "company_id": self.company_id,
            "company_name": self.company_name,
            "applications_count": self.applications_count,
            "is_remote": self.is_remote,
            "remote_modality": self.remote_modality,
            "countries_allowed": self.countries_allowed,
            "language": self.language,
            "min_salary": self.min_salary,
            "max_salary": self.max_salary,
            "perks": self.perks,
            "seniority_id": self.seniority_id,
            "seniority_name": self.seniority_name,
            "modality_id": self.modality_id,
            "modality_name": self.modality_name,
            "tags": self.tags,
            "requirements_text": self.requirements_text,
            "functions_text": self.functions_text
        }
