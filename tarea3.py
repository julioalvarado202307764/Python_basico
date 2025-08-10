


print("/---------TAREA 3---------/")
nombreLibro = []
preciosLibros = []
while True:
    print(" ¡Bienvenido a la compra de libros! ")
    print("1 -> Mascara de Zorro - Q.30")
    print("2 -> Corsario Negro - Q.500")
    print("3 -> Harry Potter - Q.100")
    print("4 -> Finalizar compra")
    libroComprado = int(input())
    if libroComprado == 1:
        preciosLibros.append(30)
        nombreLibro.append("Mascara de Zorro")
    elif libroComprado == 2:
        preciosLibros.append(500)
        nombreLibro.append("Cosario Negro")
    elif libroComprado == 3:
        preciosLibros.append(100)
        nombreLibro.append("Harry Potter")
    elif libroComprado == 4:
        break
    else:
        print("Opción no válida, intenta de nuevo.")
        continue 
    
    print("¿Deseas comprar otro libro?")
    print("1 -> Sí")
    print("2 -> No")
    comprarOtrolibro = int(input())

    if(comprarOtrolibro == 1):
        continue
    elif(comprarOtrolibro == 2):
        break

print(f"el total a pagar por: {nombreLibro} es {sum(preciosLibros)}") 