nombre_agente = input("Ingrese el nombre del agente: ")
while not nombre_agente.isalpha():
    print("Error: El nombre debe contener solo letras.")
    nombre_agente = input("Ingrese el nombre del agente: ")

energia = 100
tiempo = 12
cerraduras_abiertas = 0
alarma = False
codigo_parcial = ""


forzar_seguidos = 0
bloqueo_por_alarma = False


while energia > 0 and tiempo > 0 and cerraduras_abiertas < 3 and not bloqueo_por_alarma:

    print(f"\n---- ESTADO DE LA MISIÓN: {nombre_agente} ----")
    print(f"Energía: {energia}/100")
    print(f"Tiempo restante: {tiempo}")
    print(f"Cerraduras abiertas: {cerraduras_abiertas}/3")
    print(f"Alarma: {'ON' if alarma else 'OFF'}")
    print(f"Código parcial hackeo: '{codigo_parcial}'")
    print("-------------------------------------------------\n")

    print("1. Forzar cerradura (-20 energía, -2 tiempo)")
    print("2. Hackear panel (-10 energía, -3 tiempo)")
    print("3. Descansar (+15 energía máx 100, -1 tiempo)")

    opcion_ingreso = input("Elija una acción (1-3): ")
    while not opcion_ingreso.isdigit() or int(opcion_ingreso) not in [1, 2, 3]:
        print("Error: Ingrese una opción válida.")
        opcion_ingreso = input("Elija una acción (1-3): ")

    opcion = int(opcion_ingreso)

    if opcion == 1:
        energia -= 20
        tiempo -= 2
        forzar_seguidos += 1

        if forzar_seguidos == 3:
            print(
                "\nREGLA ANTI-SPAM: ¡La cerradura se trabó! Se activa la alarma y NO abre.")
            alarma = True
        else:
            disparo_alarma = False
            if energia < 40:
                print("\nALERTA: Tienes baja energía. Riesgo de activar la alarma.")
                numero_suerte = input(
                    "Para intentar evitarla, ingresa un número del 1 al 3: ")
                while not numero_suerte.isdigit() or int(numero_suerte) not in [1, 2, 3]:
                    numero_suerte = input("Error: Ingrese 1, 2 o 3: ")

                if int(numero_suerte) == 3:
                    disparo_alarma = True

            if disparo_alarma:
                print(
                    "¡Mala suerte! Activaste la alarma por falta de energía. La cerradura NO se abrió.")
                alarma = True
            elif not alarma:
                cerraduras_abiertas += 1
                print("¡Cerradura forzada con éxito!")

    elif opcion == 2:
        energia -= 10
        tiempo -= 3
        forzar_seguidos = 0

        print("\nIniciando proceso de hackeo...")
        for paso in range(1, 5):
            codigo_parcial += "A"
            print(
                f"Paso {paso}/4 ejecutado... Código actual: '{codigo_parcial}'")

        if len(codigo_parcial) >= 8:
            if cerraduras_abiertas < 3:
                cerraduras_abiertas += 1
                print(
                    "\n¡Hackeo exitoso! El sistema abrió automáticamente una cerradura.")
                codigo_parcial = ""
    elif opcion == 3:
        tiempo -= 1
        forzar_seguidos = 0

        recuperacion = 15
        if alarma:
            print(
                "\nCon la alarma encendida es difícil descansar... (-10 de penalización)")
            recuperacion -= 10

        energia += recuperacion
        if energia > 100:
            energia = 100

        print(f"Has descansado. Tu energía actual es: {energia}")

    if alarma and tiempo <= 3 and cerraduras_abiertas < 3:
        bloqueo_por_alarma = True


print("\n================ FIN DEL JUEGO ================")

if cerraduras_abiertas >= 3:
    print(f"¡VICTORIA! El agente {nombre_agente} logró abrir la bóveda.")
elif bloqueo_por_alarma:
    print("DERROTA (Bloqueo): Se disparó la alarma con poco tiempo y el sistema se congeló.")
elif energia <= 0:
    print("DERROTA: Te quedaste sin energía física.")
elif tiempo <= 0:
    print("DERROTA: Se te acabó el tiempo límite.")

print("--------------------------------------------------")
