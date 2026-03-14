import pandas as pd

url = "https://raw.githubusercontent.com/CesarMCuellarCha/archivosCSV/refs/heads/main/deportistas.json"

print("Cargando datos...")

datos = pd.read_json(url)

print("Total registros:", len(datos))

# Filtrar deportistas con estatura mayor a 1.85
estatura_mayor = datos[datos["estatura"] > 1.85]

# Verificar si existen resultados
if estatura_mayor.empty:
    print("No hay deportistas con estatura mayor a 1.85")
else:
    print("Deportistas encontrados:", len(estatura_mayor))
    print(estatura_mayor)

    # Guardar archivo JSON
    estatura_mayor.to_json(
        "deportistas_estatura_mayor_1.85.json",
        orient="records",
        indent=4,
        force_ascii=False
    )

    print("Archivo deportistas_estatura_mayor_1.85.json creado correctamente")