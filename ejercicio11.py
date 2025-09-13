# Menú Básico

total = 0

while True:

    print("Menú: ")
    print("1) Sumar al total")
    print("2) Ver total")
    print("0) Salir")

    menu = input("Ingrese una opcion: ")
    
    if menu == "1":
        numero = int(input("Ingresa un numero: "))
        total = total + numero
    elif menu == "2":
        print(f"El total actual es: {total}")
    elif menu == "0":
        print("Hasta pronto")
        break
    else:
        print("La opcion no es valida")