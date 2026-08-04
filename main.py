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
