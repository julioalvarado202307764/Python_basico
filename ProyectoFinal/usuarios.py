#funcion para crear un nuevo usuario
from data import usuarios

def crearUsuario(cui, nombre, edad, activo=True):
    usuario = {"cui": cui, "nombre": nombre, "edad": edad, "activo": activo, "libros": [] }
    usuarios.append(usuario)
    return "¡Usuario Agregado correctamente!"

def agregarLibro(cui, libro):
    for i in usuarios:
        if i ["cui"] == cui:
            i["libros"].append(libro)
            return f"Se agrego el libro {libro} al usuario: {i}" 
    return "No existe usuario con ese CUI"    

def buscarCui(cui):
    for i in usuarios:
        if i ["cui"] == cui:
            return i
    return "Cui no encontrado"