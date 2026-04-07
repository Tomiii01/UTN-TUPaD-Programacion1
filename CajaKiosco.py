nombre = input("Ingrese el nombre del cliente: ")

while not nombre.isalpha():
    print("Error: El nombre debe contener solo letras y no puede estar vacio.")
    nombre = input("Ingrese el nombre del cliente: ")

cantidad_ingreso = input("Ingrese la cantidad de productos a comprar: ")

while not cantidad_ingreso.isdigit() or int(cantidad_ingreso) == 0:
    print("Error: Debe ingresar un numero entero positivo mayor a cero.")
    cantidad_ingreso = input("Ingrese la cantidad de productos a comprar: ")

cantidad_productos = int(cantidad_ingreso)

total_sin_descuentos = 0
total_con_descuentos = 0

for i in range(1, cantidad_productos + 1):
    print(f"\n--- Producto {i} ---")

    precio_ingresado = input("Ingrese el precio del producto: ")
    while not precio_ingresado.isdigit():
        print("Error: El precio debe ser un número entero válido.")
        precio_ingresado = input("Ingrese el precio del producto: ")

    precio_base = int(precio_ingresado)

    descuento_ingreso = input("¿Tiene descuento? (S/N): ").lower()
    while descuento_ingreso not in ["s", "n"]:
        print("Error: Ingrese solo 'S' O 'N'.")
        descuento_ingreso = input("¿Tiene descuento? (S/N): ").lower()

    precio_final = precio_base
    if descuento_ingreso == "s":
        precio_final = precio_base * 0.90

    total_sin_descuentos += precio_base
    total_con_descuentos += precio_final

ahorro_total = total_sin_descuentos - total_con_descuentos
promedio = float(total_con_descuentos) / cantidad_productos

print("\n--- RESUMEN DE COMPRA ---")
print(f"Cliente: {nombre}")
print(f"Total sin descuentos: ${total_sin_descuentos:.2f}")
print(f"Total con descuentos: ${total_con_descuentos:.2f}")
print(f"Ahorro total: ${ahorro_total:.2f}")
print(f"Promedio por producto: ${promedio:.2f}")
print("------------------------------------------------------")
