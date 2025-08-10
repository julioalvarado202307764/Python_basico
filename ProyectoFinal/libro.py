from data import libros

def crearLibro(isbn, nombre):
    libro = {"isbn": isbn, "nombre": nombre}
    libros.append(libro)
    return "¡Libro agregado correctamente!"

def buscarLibro(isbn):
    for i in libros:
        if isbn == i["isbn"]:
            return i
    return "Libro no encontrado"