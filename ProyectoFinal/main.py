#FUNCIONALIDAD DEL PROYECTO
from data import usuarios , libros
from usuarios import crearUsuario , agregarLibro, buscarCui
from libro import buscarLibro , crearLibro
import os

def main():
        while True:
            try:
                print("Bienvenido")
                print("1 -> Agregar usuario")
                print("2 -> Agregar libro")
                print("3 -> Agregar libro a un usario")
                print("4 -> Imprimir usuario con sus libros")
                print("5 -> Imprimir libros existentes")
                print("6 -> Salir")
                opcion = int(input("Escoga una opción: "))
                if opcion == 1:
                    try:    
                        cui = int(input("Ingrese el cui del usuairo: "))
                        nombre = input("Ingresa el nombre del usuario: ")
                        edad = int(input("Ingresa la edad del usuario: ")) 
                        activo = input("Ingrese el tipo de membrecia: ")
                        res = crearUsuario(cui, nombre, edad, activo)
                        print(res)
                    except ValueError:
                        print("No puedes ingresar ese tipo de valor")    
                elif opcion == 2:
                    print("Cree un nuevo libro")
                    try:
                        isbn = int(input("Ingresa el isbn del libro: "))
                        nombre = input("Ingresa el nombre del libro: ")
                        res = crearLibro(isbn, nombre)
                        print(res)
                    except ValueError:
                        print("No puedes ingresar letras en el isbn")   
                elif opcion == 3:
                    try:
                        print("Agregue libro a un usuario")
                        cui = int(input("Ingresa el cui del usuario: "))
                        libroID = int(input("Ingrese el isbn del libro: "))
                        libro = buscarLibro(libroID)
                        res = agregarLibro(cui, libro)
                    except ValueError:
                        print("No puedes ingresar ese tipo de valor")
                    print(res)
                elif opcion == 4:
                    print("Imprimir usuarios")
                    try:
                        cui = int(input("Ingresa el cui del usuaio que desea ver: "))
                        usuario = buscarCui(cui)
                        print(f"El usuario encontrado es: {usuario}")
                    except ValueError:
                        print("No puedes ingresar ese tipo de valor") 
                elif opcion == 5:
                    print(f"Los libros existentes son {libros}")
                else:
                    print(f"Usuario: {usuarios}")
                    break
            except ValueError:
                print("No puedes ingresar letras")

if __name__ == '__main__':
    main()