import json
from pathlib import Path

# Definimos la misma ruta del archivo
RUTA_ARCHIVO_PELICULAS = Path('./peliculas_favoritas.json')

# 1. Cargar la información usando json.load()
try:
    with RUTA_ARCHIVO_PELICULAS.open('r', encoding='utf-8') as f:
        # Deserializa el contenido JSON y lo convierte de nuevo a una lista de Python.
        datos_cargados = json.load(f)

    print("\n🎬 Datos de Películas Cargados:")
    print("-" * 35)

    # 2. Visualizar los datos recorriendo la lista cargada
    for pelicula in datos_cargados:
        actores_str = ", ".join(pelicula["actores_principales"])
        
        print(f"  Título: {pelicula['titulo']} ({pelicula['año_estreno']})")
        print(f"  País: {pelicula['pais_origen']}")
        print(f"  Actores: {actores_str}\n")
        
except FileNotFoundError:
    print(f"\n❌ Error: No se encontró el archivo {RUTA_ARCHIVO_PELICULAS}. Asegúrate de ejecutar la sección de 'Guardar' primero.")
except json.JSONDecodeError:
    print(f"\n❌ Error: El archivo {RUTA_ARCHIVO_PELICULAS} no tiene un formato JSON válido.")
except OSError as e:
    print(f"\n❌ Error del sistema operativo al leer: {e}")