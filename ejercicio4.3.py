import pandas as pd

url = "https://raw.githubusercontent.com/CesarMCuellarCha/archivosCSV/refs/heads/main/deportistas.json"

print("Cargando datos...")

datos = pd.read_json(url)

print("Total registros:", len(datos))

# Filtrar mujeres que practican baloncesto
baloncesto = datos[
    (datos["sexo"] == "Femenino") &
    (datos["deporte"] == "Baloncesto")
]

# Verificar si hay resultados
if baloncesto.empty:
    print("No hay ninguna deportista de baloncesto")
else:
    promedio = baloncesto["edad"].mean()
    print("Promedio de edad de las mujeres en baloncesto:", promedio)