import json
from pathlib import Path

# 1. Definir la ruta del archivo de salida
RUTA_ARCHIVO_PELICULAS = Path('./peliculas_favoritas.json')

# 2. Crear la estructura de datos para las 5 películas
peliculas_data = [
    {
        "titulo": "Misery (Adaptación de Stephen King)",
        "año_estreno": 1990,
        "pais_origen": "Estados Unidos",
        "actores_principales": ["Kathy Bates", "James Caan"]
    },
    {
        "titulo": "Volver al Futuro I",
        "año_estreno": 1985,
        "pais_origen": "Estados Unidos",
        "actores_principales": ["Michael J. Fox", "Christopher Lloyd"]
    },
    {
        "titulo": "Harry Potter y la Orden del Fénix",
        "año_estreno": 2007,
        "pais_origen": "Reino Unido",
        "actores_principales": ["Daniel Radcliffe", "Emma Watson", "Rupert Grint"]
    },
    {
        "titulo": "Sinister (La de Terror)",
        "año_estreno": 2012,
        "pais_origen": "Estados Unidos",
        "actores_principales": ["Ethan Hawke", "Juliet Rylance"]
    },
    {
        "titulo": "Star Wars: Episodio V - El Imperio Contraataca",
        "año_estreno": 1980,
        "pais_origen": "Estados Unidos",
        "actores_principales": ["Mark Hamill", "Harrison Ford", "Carrie Fisher"]
    }
]

# 3. Guardar la información usando json.dump()
try:
    with RUTA_ARCHIVO_PELICULAS.open('w', encoding='utf-8') as f:
        # Serializa y escribe los datos en formato JSON, usando indent=2 para legibilidad.
        json.dump(peliculas_data, f, indent=2, ensure_ascii=False)
    
    print(f"✅ Se han guardado 5 películas en: {RUTA_ARCHIVO_PELICULAS.resolve()}!")

except OSError as e:
    print(f"❌ Error al guardar el archivo: {e}")