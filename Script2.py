nombre = input("Ingrese su nombre: ")
apellido = input("Ingrese su apellido: ")
codigo = input("Ingrese código-sección: ")
sede = input("Ingrese sede: ")


with open("datos.txt", "a") as archivo:
    archivo.write(f"{nombre},{apellido},{codigo},{sede}\n")

print("\nDatos guardados correctamente.")


print("\n--- Lista completa de registros ---")
with open("datos.txt", "r") as archivo:
    for linea in archivo:
        datos = linea.strip().split(",")
        print(f"Nombre: {datos[0]} {datos[1]} | Código: {datos[2]} | Sede: {datos[3]}")
