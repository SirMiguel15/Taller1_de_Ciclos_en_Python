# Suma hasta 0 (sentinela)

suma = 0
contador = 0

while True:
    monto = float(input("Ingresa un monto decimal (0 para terminar): "))
    if monto == 0:
        break
    suma = suma + monto
    contador += 1
    
print(f"La cantidas de montos ingresados es: {contador}")
print(f"El total de los montos es: {suma}")