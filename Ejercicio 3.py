import csv
from pathlib import Path

# --- CONFIGURACIÓN ---
RUTA_CSV = Path('./songs_normalize.csv')
ARTISTA_BUSCADO = "Bruno Mars"
POPULARIDAD_MINIMA = 70
# ---------------------

# Variables para almacenar resultados
canciones_bruno_mars = []
conteo_popularidad_alta = 0
generos_disponibles = set() # Usamos un set para almacenar géneros únicos automáticamente

try:
    # 1. Abrir el archivo usando with y csv.DictReader
    # Usamos newline='' (Buena Práctica CSV) y 'utf-8' (Codificación recomendada)
    with RUTA_CSV.open('r', newline='', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        
        # Iterar sobre cada fila (diccionario) del archivo
        for row in reader:
            
            # 2. Tarea C: Registrar Géneros
            # Los géneros pueden ser compuestos (ej: 'rock, pop'), por eso usamos el set
            generos_disponibles.add(row['genre'])

            # 3. Tarea A: Buscar Bruno Mars
            if row['artist'] == ARTISTA_BUSCADO:
                canciones_bruno_mars.append(row['song'])
                
            # 4. Tarea B: Contar Popularidad > 70
            try:
                # La columna es leída como string; la convertimos a int para comparar
                if int(row['popularity']) > POPULARIDAD_MINIMA:
                    conteo_popularidad_alta += 1
            except ValueError:
                # Manejo de error si 'popularity' no es un número
                continue 

except FileNotFoundError:
    print("❌ Error: No se encontró el archivo 'songs_normalize.csv'.")
except Exception as e:
    print(f"❌ Ocurrió un error inesperado al procesar el CSV: {e}")


# --- IMPRESIÓN DE RESULTADOS ---

print("\n--- Resultados del Análisis (Usando Módulo CSV Estándar) ---")

# a) Buscar cuántos y cuáles temas hay de Bruno Mars
print(f"\na) Canciones encontradas para {ARTISTA_BUSCADO}:")
print(f"   - Cantidad total: {len(canciones_bruno_mars)}")
print(f"   - Títulos: {canciones_bruno_mars}")

# b) Calcular cuántas canciones tienen más de 70 puntos de popularidad
print(f"\nb) Canciones con popularidad > {POPULARIDAD_MINIMA}:")
print(f"   - Cantidad total: {conteo_popularidad_alta}")

# c) Mostrar un listado de los géneros disponibles
# Convertimos el set a lista y la ordenamos para mejor visualización
generos_ordenados = sorted(list(generos_disponibles))
print("\nc) Listado de Géneros disponibles:")
print(generos_ordenados)
print(f"   - Total de géneros únicos: {len(generos_ordenados)}")