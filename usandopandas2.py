import pandas as pd

print(" ANALISIS DEL INVENTARIO ")

datos = pd.read_csv("inventario.csv")

producto_costoso = datos.loc[datos["precio"].idxmax()]

print("Producto más costoso:")
print("Codigo:", producto_costoso["codigo"])
print("Nombre:", producto_costoso["nombre"])
print("Precio:", producto_costoso["precio"])

producto_cantidad = datos.loc[datos["cantidad"].idxmax()]

print("Producto con mayor cantidad en inventario:")
print("Codigo:", producto_cantidad["codigo"])
print("Nombre:", producto_cantidad["nombre"])
print("Cantidad:", producto_cantidad["cantidad"])

datos["valor_total"] = datos["precio"] * datos["cantidad"]

datos.to_csv("inventario_actualizado.csv", index=False)

print("Archivo inventario_actualizado.csv generado correctamente")