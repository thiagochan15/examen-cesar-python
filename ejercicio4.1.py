import pandas as pd

# URL del archivo JSON
url = "https://raw.githubusercontent.com/CesarMCuellarCha/archivosCSV/refs/heads/main/deportistas.json"

print("Cargando datos...")

# Leer JSON desde internet
datos = pd.read_json(url)

print("Total registros:", len(datos))

# Filtrar deportistas mujeres
mujeres = datos[datos["sexo"] == "Femenino"]

print("Total mujeres:", len(mujeres))

# Exportar a nuevo archivo
mujeres.to_json("deportistas_mujeres.json", orient="records", indent=4)

print("Archivo deportistas_mujeres.json creado correctamente")