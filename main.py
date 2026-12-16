import random

# Definición de los dados
dados = {
    1: 4,    # D4
    2: 6,    # D6
    3: 8,    # D8
    4: 10,   # D10 unidades
    5: 100,  # D10 decenas
    6: 12,   # D12
    7: 20    # D20
}
# Mostrar opciones
print("1 <- D4 = 4")
print("2 <- D6 = 6")
print("3 <- D8 = 8")
print("4 <- D10u = 10")
print("5 <- D10d = 100")
print("6 <- D12 = 12")
print("7 <- D20 = 20")
# Solicitar información
tipodedado = int(input("Dime el tipo de dado: "))
tiradas = int(input("Dime el número de tiradas: "))
# Verificar que el dado sea válido
if tipodedado in dados and tiradas > 0:
    # Obtener el número de caras
    caras = dados[tipodedado]
    # Realizar las tiradas
    i = 0
    while i < tiradas:
        resultado = random.randint(1, caras)
        print("Tirada", i + 1, ":", resultado)
        i += 1
else:
    print("Opción de dado o número de tiradas inválido.")
