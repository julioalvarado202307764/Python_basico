print("Tarea 2")
num1 = int(input("Ingrese el primer número: "))
num2 = int(input("Ingrese el segundo número: "))

print("/---Menú Calculadora---/")
print("Ingrese el número de operación que desea realizar")
print("1 -> SUMA")
print("2 -> RESTA")
print("3 -> MULTIPLICACIÓN")
print("4 -> DIVISIÓN")
numeroIngresado = int(input())

if(numeroIngresado == 1):
    Resultado = num1 + num2
    print("El Resultado de la suma es:", str(Resultado))
elif(numeroIngresado == 2):
    Resultado = num1 - num2
    print("El Relsultado de la resta:", str(Resultado))
elif(numeroIngresado == 3):
    Resultado = num1 * num2
    print("El Resultado de la multiplicación es:", str(Resultado))
elif(numeroIngresado == 4):
    if(num2 == 0):
         print("Error, No puedes dividir dentro de 0")
    else:
        Resultado = num1 / num2
        print("El Resultado de la división es:", str(int(Resultado)))


