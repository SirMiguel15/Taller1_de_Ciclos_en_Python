# Minimo y Maximos sentinela vacio

dato = input("Ingrese un número (enter vacio para terminar): ")

if dato == "":
    print("No se ingresaron datos")

else:
    numero = float(dato)
    minimo = numero
    maximo = numero

    while True:
        dato = input("Ingrese un número (enter vacio para terminar): ")
        if dato == "":
            break
        numero = float(dato)
        if numero < minimo:
            minimo = numero
        if numero > maximo:
            maximo = numero
        
    print(f"Mínimo: {minimo}")
    print(f"Máximo: {maximo}")