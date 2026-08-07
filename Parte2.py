    # ---------- PARTE 2 (Responsable 2) ----------
    adivinado = False

    while intentos < max_intentos:
        numero = int(input("Ingrese un numero: "))
        intentos += 1

        if numero == numero_secreto:
            print(f"¡Felicidades! Adivinaste el número secreto en {intentos} intento(s).")
            adivinado = True
            break
        elif numero < numero_secreto:
            print("El número secreto es mayor que el número ingresado.")
        else:
            print("El número secreto es menor que el número ingresado.")

    if not adivinado:
        print(f"Perdiste. El número secreto era {numero_secreto}.")