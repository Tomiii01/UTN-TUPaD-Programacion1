operador = input("Ingrese el nombre del operador: ")
while not operador.isalpha():
    print("Error: El nombre debe contener solo letras.")
    operador = input("Ingrese el nombre del operador: ")

lun1 = ""
lun2 = ""
lun3 = ""
lun4 = ""

mar1 = ""
mar2 = ""
mar3 = ""

sistema_activo = True


while sistema_activo:
    print(f"\n--- SISTEMA DE TURNOS (Operador: {operador}) ---")
    print("1. Reservar turno")
    print("2. Cancelar turno (por nombre)")
    print("3. Ver agenda del día")
    print("4. Ver resumen general")
    print("5. Cerrar sistema")

    opcion_ingreso = input("Elija una opción (1-5): ")
    while not opcion_ingreso.isdigit() or int(opcion_ingreso) < 1 or int(opcion_ingreso) > 5:
        print("Error: Ingrese un número válido entre 1 y 5.")
        opcion_ingreso = input("Elija una opción (1-5): ")

    opcion = int(opcion_ingreso)

    if opcion == 1:
        print("\n--- Reservar Turno ---")
        print("1. Lunes")
        print("2. Martes")
        dia_ingreso = input("Elija el día (1 o 2): ")
        while not dia_ingreso.isdigit() or int(dia_ingreso) not in [1, 2]:
            print("Error: Elija 1 para Lunes o 2 para Martes.")
            dia_ingreso = input("Elija el día (1 o 2): ")
        dia = int(dia_ingreso)

        paciente = input("Nombre del paciente: ")
        while not paciente.isalpha():
            print("Error: El nombre debe contener solo letras.")
            paciente = input("Nombre del paciente: ")

        if dia == 1:
            if paciente == lun1 or paciente == lun2 or paciente == lun3 or paciente == lun4:
                print("Error: El paciente ya tiene un turno reservado para el Lunes.")
            elif lun1 == "":
                lun1 = paciente
                print("¡Turno 1 de Lunes reservado con éxito!")
            elif lun2 == "":
                lun2 = paciente
                print("¡Turno 2 de Lunes reservado con éxito!")
            elif lun3 == "":
                lun3 = paciente
                print("¡Turno 3 de Lunes reservado con éxito!")
            elif lun4 == "":
                lun4 = paciente
                print("¡Turno 4 de Lunes reservado con éxito!")
            else:
                print("No hay cupos disponibles para el Lunes.")

        elif dia == 2:
            if paciente == mar1 or paciente == mar2 or paciente == mar3:
                print("Error: El paciente ya tiene un turno reservado para el Martes.")
            elif mar1 == "":
                mar1 = paciente
                print("¡Turno 1 de Martes reservado con éxito!")
            elif mar2 == "":
                mar2 = paciente
                print("¡Turno 2 de Martes reservado con éxito!")
            elif mar3 == "":
                mar3 = paciente
                print("¡Turno 3 de Martes reservado con éxito!")
            else:
                print("No hay cupos disponibles para el Martes.")

    elif opcion == 2:
        print("\n--- Cancelar Turno ---")
        print("1. Lunes")
        print("2. Martes")
        dia_ingreso = input("Elija el día (1 o 2): ")
        while not dia_ingreso.isdigit() or int(dia_ingreso) not in [1, 2]:
            print("Error: Elija 1 o 2.")
            dia_ingreso = input("Elija el día (1 o 2): ")
        dia = int(dia_ingreso)

        paciente = input("Nombre del paciente a cancelar: ")
        while not paciente.isalpha():
            print("Error: Debe ser solo letras.")
            paciente = input("Nombre del paciente a cancelar: ")

        encontrado = False

        if dia == 1:
            if lun1 == paciente:
                lun1 = ""
                encontrado = True
            elif lun2 == paciente:
                lun2 = ""
                encontrado = True
            elif lun3 == paciente:
                lun3 = ""
                encontrado = True
            elif lun4 == paciente:
                lun4 = ""
                encontrado = True
        else:
            if mar1 == paciente:
                mar1 = ""
                encontrado = True
            elif mar2 == paciente:
                mar2 = ""
                encontrado = True
            elif mar3 == paciente:
                mar3 = ""
                encontrado = True

        if encontrado:
            print(f"Turno cancelado para {paciente}.")
        else:
            print("No se encontró ningún turno con ese nombre para el día seleccionado.")

    elif opcion == 3:
        print("\n--- Ver Agenda ---")
        print("1. Lunes")
        print("2. Martes")
        dia_ingreso = input("Elija el día (1 o 2): ")
        while not dia_ingreso.isdigit() or int(dia_ingreso) not in [1, 2]:
            dia_ingreso = input("Elija 1 o 2: ")
        dia = int(dia_ingreso)

        if dia == 1:
            print("\nAgenda Lunes:")
            print(f"Turno 1: {lun1 if lun1 != '' else '(libre)'}")
            print(f"Turno 2: {lun2 if lun2 != '' else '(libre)'}")
            print(f"Turno 3: {lun3 if lun3 != '' else '(libre)'}")
            print(f"Turno 4: {lun4 if lun4 != '' else '(libre)'}")
        else:
            print("\nAgenda Martes:")
            print(f"Turno 1: {mar1 if mar1 != '' else '(libre)'}")
            print(f"Turno 2: {mar2 if mar2 != '' else '(libre)'}")
            print(f"Turno 3: {mar3 if mar3 != '' else '(libre)'}")

    elif opcion == 4:
        print("\n--- Resumen General ---")

        ocupados_lun = 0
        if lun1 != "":
            ocupados_lun += 1
        if lun2 != "":
            ocupados_lun += 1
        if lun3 != "":
            ocupados_lun += 1
        if lun4 != "":
            ocupados_lun += 1
        libres_lun = 4 - ocupados_lun

        ocupados_mar = 0
        if mar1 != "":
            ocupados_mar += 1
        if mar2 != "":
            ocupados_mar += 1
        if mar3 != "":
            ocupados_mar += 1
        libres_mar = 3 - ocupados_mar

        print(f"Lunes -> Ocupados: {ocupados_lun} | Disponibles: {libres_lun}")
        print(
            f"Martes -> Ocupados: {ocupados_mar} | Disponibles: {libres_mar}")

        if ocupados_lun > ocupados_mar:
            print("El día con más turnos ocupados es: Lunes")
        elif ocupados_mar > ocupados_lun:
            print("El día con más turnos ocupados es: Martes")
        else:
            print("Hay un empate de turnos ocupados entre Lunes y Martes.")

    elif opcion == 5:
        print("\nCerrando el sistema.")
        sistema_activo = False
