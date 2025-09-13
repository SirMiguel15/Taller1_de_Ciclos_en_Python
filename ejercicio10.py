# Bandera de busqueda

bandera = False

while True:
    nombre = input("Ingresa un nombre (enter vacio para terminar): ")
    if nombre == "":
        break
    if nombre[0] == "A" or nombre[0] == "a":
        bandera = True

if bandera:
    print("Aparecio un nombre que empieza con la letra 'A' al menos una vez")
else:
    print("No aparecio ningun nombre que empieza con la letra 'A'")