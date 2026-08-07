import random

jugar = True

while jugar:
    print("1. Fácil (1-10)")
    print("2. Medio (1-20)")
    print("3. Difícil (1-50)")

    nivel = int(input("Seleccione un nivel: "))

    if nivel == 1:
        rango_min, rango_max = 1, 10
    elif nivel == 2:
        rango_min, rango_max = 1, 20
    elif nivel == 3:
        rango_min, rango_max = 1, 50
    else:
        print("Opción inválida, se usará nivel medio (1-20).")
        rango_min, rango_max = 1, 20

    numero_secreto = random.randint(rango_min, rango_max)
    intentos = 0
    max_intentos = 5   # límite de intentos

   # Responsable 2: ciclo de intentos

intentos = 0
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



#parte 3
respuesta = input("\n¿Desea jugar otra vez? (S/N): ").upper()

if respuesta == "N":
    jugar = False
    print("Gracias por jugar. ¡Hasta luego!")

elif respuesta == "S":
    print("\n¡Vamos a jugar otra vez!")

else:
    print("\nRespuesta no válida.")
    print("El juego finalizará.")
    jugar = False
