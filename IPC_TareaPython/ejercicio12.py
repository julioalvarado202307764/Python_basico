#EJERCICIO 12 


print("/---Ejercicio 12---/")
palabra = input("Ingresa una palabra: ")
vocales = "aeiou"
contador = 0

for letra in palabra:
    if letra in vocales:
        contador += 1

print(f"Número de vocales: {contador}")