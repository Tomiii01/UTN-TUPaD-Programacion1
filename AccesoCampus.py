usuario_correcto = "tomas"
clave_correcta = "tomas123"

intentos = 0
bloqueado = False
ingreso_exitoso = False

while intentos < 3 and not ingreso_exitoso:
    print(f"\n--- Intento {intentos + 1} de 3 ---")
    usuario_ingresado = input("Usuario: ")
    clave_ingresada = input("Clave: ")

    if usuario_ingresado == usuario_correcto and clave_ingresada == clave_correcta:
        ingreso_exitoso = True
        print("\n¡Bienvenido al sistema!")
    else:
        print("Usuario o clave incorrectos.")
        intentos += 1

if intentos == 3 and not ingreso_exitoso:
    print("\nError: Cuenta bloqueada. Has superado el límite de intentos.")
    bloqueado = True


if ingreso_exitoso and not bloqueado:
    continuar_menu = True

    while continuar_menu:
        print("\n=== MENÚ DE ACCIONES ===")
        print("1. Ver estado de inscripción")
        print("2. Cambiar clave")
        print("3. Mostrar mensaje motivacional")
        print("4. Salir")

        opcion_ingreso = input("Elija una opción (1-4): ")

        while not opcion_ingreso.isdigit() or int(opcion_ingreso) < 1 or int(opcion_ingreso) > 4:
            print("Error: Opción inválida. Ingrese un número del 1 al 4.")
            opcion_ingreso = input("Elija una opción (1-4): ")

        opcion = int(opcion_ingreso)

        if opcion == 1:
            print("\n--- Estado actual: Inscripto.")

        elif opcion == 2:
            nueva_clave = input(
                "\nIngrese su nueva clave (mínimo 6 caracteres): ")

            while len(nueva_clave) < 6:
                print("Error: La clave debe tener al menos 6 caracteres.")
                nueva_clave = input(
                    "Ingrese su nueva clave (mínimo 6 caracteres): ")

            confirmacion_clave = input("Confirme su nueva clave: ")

            if nueva_clave == confirmacion_clave:
                clave_correcta = nueva_clave
                print("¡Clave cambiada con éxito!")
            else:
                print("Error: Las claves no coinciden. Inténtalo de nuevo.")
        elif opcion == 3:
            print(
                "\n-- Mensaje del día: Sos un capo pibe, seguí adelante!.")
        elif opcion == 4:
            print("\n¡Gracias por usar el sistema! Hasta pronto.")
            continuar_menu = False
