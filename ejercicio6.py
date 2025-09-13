# Promedio de N números

N = int(input("¿Cuantos numeros desea ingresar?: "))

acum = 0

for i in range (N):
    x = float(input("Ingresa un nuevo numero: "))
    acum += x
promedio = acum/N

print(f"El promedio es de: {promedio:.2f}")