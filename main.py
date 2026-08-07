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

    # ---------- PARTE 2 (Responsable 2): menú y operaciones ----------
while opcion != 5:
    print("\n--- MENÚ ---")
    print("1. Consultar saldo")
    print("2. Depositar dinero")
    print("3. Retirar dinero")
    print("4. Ver historial de movimientos")
    print("5. Salir")

    opcion = int(input("Selecciona una opción: "))

    if opcion == 1:
        print(f"💵 Tu saldo actual es: ${usuarios[usuario]['saldo']:.2f}")

    elif opcion == 2:
        monto = float(input("Ingresa el monto a depositar: "))
        if monto > 0:
            usuarios[usuario]["saldo"] += monto
            usuarios[usuario]["movimientos"].append(f"Depósito: +${monto:.2f}")
            print(f"✅ Depósito realizado. Nuevo saldo: ${usuarios[usuario]['saldo']:.2f}")
        else:
            print("❌ El monto a depositar debe ser mayor que cero.")

    elif opcion == 3:
        monto = float(input("Ingresa el monto a retirar: "))
        if monto <= 0:
            print("❌ El monto a retirar debe ser mayor que cero.")
        elif monto > usuarios[usuario]["saldo"]:
            print("❌ Saldo insuficiente para realizar el retiro.")
        else:
            usuarios[usuario]["saldo"] -= monto
            usuarios[usuario]["movimientos"].append(f"Retiro: -${monto:.2f}")
            print(f"✅ Retiro realizado. Nuevo saldo: ${usuarios[usuario]['saldo']:.2f}")



#parte 3
if intentos == MAX_intentos and numero != numero_secreto:
    print("¡Haz perdido!")
    print("El numero secreto era:", numero_secreto)
respuesta = input("¿Desea jugar otra vez? (S/N): ").upper()

if respuesta == "N":
    jugar = False
elif respuesta != "S":
    print("Opcion no valida. El juego finalizara.")
    jugar = False
