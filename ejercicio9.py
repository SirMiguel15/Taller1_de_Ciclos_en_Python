# Valdacion simple de nota

while True:
    n = float(input("Ingrese una nota entre 0 y 5: "))
    if n < 0 and n > 5:
        continue
    if n >= 0 and n <= 5:
        print(n)
        break