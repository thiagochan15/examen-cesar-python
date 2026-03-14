import csv

with open("inventario.csv", "w", newline="", encoding="utf-8") as archivo:
    escritor = csv.writer(archivo)


    escritor.writerow(["codigo", "nombre", "precio", "cantidad"])

    escritor.writerow(["AAA1", "televisor", 12000000, 10])
    escritor.writerow(["AAA2", "monitores", 8000000, 15])
    escritor.writerow(["AAA3", "generadores", 900000, 5])
    escritor.writerow(["AAA4", "Audifonos", 120000, 8])
    escritor.writerow(["AAA5", "Webcam", 150000, 6])

print("creando archivo csv")

total_inventario = 0

with open("inventario.csv", "r", encoding="utf-8") as archivo:
    lector = csv.DictReader(archivo)

    print("Lista de productos:")
    print("codigo","nombre","precio","cantidad")

    for fila in lector:
        codigo = fila["codigo"]
        nombre = fila["nombre"]
        precio = int(fila["precio"])
        cantidad = int(fila["cantidad"])

        print(codigo, nombre, precio, cantidad)

        total_inventario += precio * cantidad
        
print("Valor total del inventario:", total_inventario)