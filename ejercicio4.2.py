import pandas as pd

url = "https://raw.githubusercontent.com/CesarMCuellarCha/archivosCSV/refs/heads/main/deportistas.json"

print("Cargando datos...")

datos = pd.read_json(url)

print("Total registros:", len(datos))

print("Deportes disponibles:")
print(datos["deporte"].unique())

# Filtro
ciclismo = datos[
    (datos["deporte"].str.contains("Ciclismo", case=False)) &
    (datos["edad"] >= 28) &
    (datos["edad"] <= 35)
]

print("Ciclistas encontrados:", len(ciclismo))
print(ciclismo)

ciclismo.to_json(
    "deportistas_ciclismo_ruta.json",
    orient="records",
    indent=4,
    force_ascii=False
)

print("Archivo creado correctamente")