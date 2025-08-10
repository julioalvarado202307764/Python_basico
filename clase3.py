# Operadores Texto y Numéricos
# str convierte números a textos. 3 -> "3"
print("El numero de la suerte es: " + str(3))
print( int(4 / 2 * 3) )
print(int("3") + 4)
# print(int("g"))

print(float(78))
print(int(40.6)) # 40.6 -> 40

# Operadores Booleanos - True y False
print(True)
print("True")
print(True == "True")
print(8 == 8.0)

print("hola" == "hola ")
print("hola" > "hola ")
    # 4 > 5 -> Falso
print(4 > 3)
print(True > False)
    # 1 > 0

print(True and False)
print((3 > 2) and (5 == "5"))
    # True and False
    # False

print((5 == "5") or (3 > 2))

print(not True)

print((3 > 2) and not (5 == "5"))
    # True and Not False
    # True and True
    # True