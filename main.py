import random

jugar = True

while jugar:

    print("\n1. Fácil (1-10)")
    print("2. Medio (1-20)")
    print("3. Difícil (1-50)")

    # Valida la opción elegida y evita errores si se ingresa texto.
    while True:
        try:
            nivel = int(input("\nSeleccione un nivel: "))

            if nivel == 1:
                rango_min, rango_max = 1, 10
                break
            elif nivel == 2:
                rango_min, rango_max = 1, 20
                break
            elif nivel == 3:
                rango_min, rango_max = 1, 50
                break
            else:
                print("\nSeleccione 1, 2 o 3.")

        except ValueError:
            print("\nDebe ingresar un número.")

    # Genera el número secreto según el nivel seleccionado.
    numero_secreto = random.randint(rango_min, rango_max)

    intentos = 0
    max_intentos = 5
    adivinado = False

    while intentos < max_intentos:

        # Valida que el dato sea un número y esté dentro del rango.
        while True:
            try:
                numero = int(input("\nIngrese un número: "))

                if rango_min <= numero <= rango_max:
                    break
                else:
                    print(f"\nIngrese un número entre {rango_min} y {rango_max}.")

            except ValueError:
                print("\nDebe ingresar un número.")

        intentos += 1

        # Compara el número ingresado con el número secreto.
        if numero == numero_secreto:
            print(f"\n¡Felicidades! Adivinaste el número secreto en {intentos} intento(s).")
            adivinado = True
            break

        elif numero < numero_secreto:
            print("\nEl número secreto es mayor que el número ingresado.")

        else:
            print("\nEl número secreto es menor que el número ingresado.")

    if not adivinado:
        print("\n¡Has perdido!")
        print(f"El número secreto era: {numero_secreto}")

    # Pregunta si el usuario desea comenzar una nueva partida.
    respuesta = input("\n¿Desea jugar otra vez? (S/N): ").upper()

    # Valida que la respuesta sea únicamente S o N.
    while respuesta not in ("S", "N"):
        respuesta = input("\nIngrese S para continuar o N para salir: ").upper()

    # Si responde N, termina el ciclo principal.
    if respuesta == "N":
        jugar = False

print("\nGracias por jugar. ¡Hasta la próxima!")