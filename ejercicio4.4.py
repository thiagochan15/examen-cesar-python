import pandas as pd

url = "https://raw.githubusercontent.com/CesarMCuellarCha/archivosCSV/refs/heads/main/deportistas.json"

print("Cargando datos...")

datos = pd.read_json(url)

print("Total registros:", len(datos))

# Filtrar deportistas masculinos
masculinos = datos[datos["sexo"] == "Masculino"]

# Verificar si hay hombres
if masculinos.empty:
    print("No hay deportistas masculinos registrados")
else:
    # Encontrar el de mayor edad
    mayor = masculinos.loc[masculinos["edad"].idxmax()]

    print("\nDeportista masculino de mayor edad:")
    print(mayor)