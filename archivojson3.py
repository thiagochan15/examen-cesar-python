import json
import pandas as pd

print("ANALISIS DE VOTACIONES")

datos = [
{"Departamento":"BOYACA",
 "Cantidad_Votantes_Hombres":2200,
 "Cantidad_Votantes_Mujeres":2100},
{"Departamento":"CAUCA",
 "Cantidad_Votantes_Hombres":4900,
 "Cantidad_Votantes_Mujeres":3950},
{"Departamento":"HUILA",
 "Cantidad_Votantes_Hombres":8000,
 "Cantidad_Votantes_Mujeres":9000},
{"Departamento":"VALLE",
 "Cantidad_Votantes_Hombres":7000,
 "Cantidad_Votantes_Mujeres":7200},
{"Departamento":"NARIÑO",
 "Cantidad_Votantes_Hombres":3000,
 "Cantidad_Votantes_Mujeres":2000},
{"Departamento":"TOLIMA",
 "Cantidad_Votantes_Hombres":2000,
 "Cantidad_Votantes_Mujeres":2100},
{"Departamento":"CUNDINAMARCA",
 "Cantidad_Votantes_Hombres":3000,
 "Cantidad_Votantes_Mujeres":1800},
{"Departamento":"SANTANDER",
 "Cantidad_Votantes_Hombres":9000,
 "Cantidad_Votantes_Mujeres":9500},
{"Departamento":"PUTUMAYO",
 "Cantidad_Votantes_Hombres":5400,
 "Cantidad_Votantes_Mujeres":2600},
{"Departamento":"CAQUETA",
 "Cantidad_Votantes_Hombres":1000,
 "Cantidad_Votantes_Mujeres":1200}
]

with open("elecciones.json","w",encoding="utf-8") as archivo:
    json.dump(datos,archivo,indent=4)

print("Archivo elecciones.json creado")

df = pd.read_json("elecciones.json")

resultado = []

for _,fila in df.iterrows():

    hombres = fila["Cantidad_Votantes_Hombres"]
    mujeres = fila["Cantidad_Votantes_Mujeres"]

    if mujeres > hombres:

        total = hombres + mujeres

        resultado.append({
            "Departamento": fila["Departamento"],
            "Cantidad_Votantes_Hombres": hombres,
            "Cantidad_Votantes_Mujeres": mujeres,
            "Total_Votantes": total,
            "Porcentaje_Hombres": round(hombres/total,2),
            "Porcentaje_Mujeres": round(mujeres/total,2)
        })
        
with open("mayoria_mujeres_departamento.json","w",encoding="utf-8") as archivo:
    json.dump(resultado,archivo,indent=4)

print("Archivo mayoria_mujeres_departamento.json creado correctamente")
print("Departamentos donde votaron más mujeres:", len(resultado))