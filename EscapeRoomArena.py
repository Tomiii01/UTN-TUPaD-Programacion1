print("--- BIENVENIDO A LA ARENA ---")
nombre = input("Nombre del Gladiador: ")

while not nombre.isalpha():
    print("Error: Solo se permiten letras.")
    nombre = input("Nombre del Gladiador: ")


vida_gladiador = 100
vida_enemigo = 100
pociones = 3
ataque_pesado_base = 15
ataque_enemigo = 12

print("\n=== INICIO DEL COMBATE ===")

while vida_gladiador > 0 and vida_enemigo > 0:
    print(f"\n{nombre} (HP: {vida_gladiador}) vs Enemigo (HP: {vida_enemigo}) | Pociones: {pociones}")

    print("Elige acción:")
    print("1. Ataque Pesado")
    print("2. Ráfaga Veloz")
    print("3. Curar")

    opcion_ingreso = input("Opción: ")

    while not opcion_ingreso.isdigit() or int(opcion_ingreso) not in [1, 2, 3]:
        print("Error: Ingrese un número válido (1, 2 o 3).")
        opcion_ingreso = input("Opción: ")

    opcion = int(opcion_ingreso)
    turno_completado = False

    if opcion == 1:
        if vida_enemigo < 20:
            danio_final = float(ataque_pesado_base * 1.5)
            print("¡Golpe Crítico!")
        else:
            danio_final = float(ataque_pesado_base)

        vida_enemigo -= int(danio_final)
        print(
            f">> ¡Atacaste al enemigo por {int(danio_final)} puntos de daño!")
        turno_completado = True

    elif opcion == 2:
        print(">> ¡Inicias una ráfaga de golpes!")
        for i in range(3):
            vida_enemigo -= 5
            print("> Golpe conectado por 5 de daño")
        turno_completado = True

    elif opcion == 3:
        if pociones > 0:
            vida_gladiador += 30
            pociones -= 1
            if vida_gladiador > 100:
                vida_gladiador = 100
            print(f">> ¡Te has curado! Vida actual: {vida_gladiador}")
            turno_completado = True
        else:
            print("¡No quedan pociones! Pierdes el turno.")
            turno_completado = True

    if turno_completado and vida_enemigo > 0:
        vida_gladiador -= ataque_enemigo
        print(f">> ¡El enemigo contraataca por {ataque_enemigo} puntos!")


print("\n=== EL COMBATE HA TERMINADO ===")

if vida_gladiador > 0:
    print(f"¡VICTORIA! {nombre} ha ganado la batalla.")
else:
    print("DERROTA. Has perdido el combate.")
