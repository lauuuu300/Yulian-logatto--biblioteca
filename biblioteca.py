import json
import os

# Ruta global del archivo
ARCHIVO = "/home/camper/semanasanta/biblioteca/data/libros.json"


# funciones auxiliares

def cargar_libros():
    """Carga los libros desde el archivo JSON, devuelve lista vacía si no existe."""
    if not os.path.exists(ARCHIVO):
        return []
    try:
        with open(ARCHIVO, "r", encoding="utf-8") as f:
            return json.load(f)
    except json.JSONDecodeError:
        return []


def guardar_libros(lista):
    """Guarda la lista de libros en el archivo JSON, crea carpeta si no existe."""
    os.makedirs(os.path.dirname(ARCHIVO), exist_ok=True)
    with open(ARCHIVO, "w", encoding="utf-8") as f:
        json.dump(lista, f, indent=4, ensure_ascii=False)



# registrar libro

def registrar_libro():
    print("====== Registrar un nuevo libro ======")
    titulo = input("Ingrese el título del libro: ").strip()
    autor = input("Ingrese el autor del libro: ").strip()
    genero = input("Ingrese el género del libro: ").strip()

    try:
        anio = int(input("Ingrese el año de publicación: "))
    except ValueError:
        print("Error: El año debe ser un número. Se asignará 0 por defecto.")
        anio = 0

    libro = {
        "titulo": titulo,
        "autor": autor,
        "genero": genero,
        "anio": anio,
        "estado": True,
        "prestado": False
    }

    lista = cargar_libros()
    lista.append(libro)
    guardar_libros(lista)

    print(f"\n📚 Libro '{titulo}' registrado con éxito.")
    
# ver inventario

def ver_inventario():
    lista = cargar_libros()
    if not lista:
        print("No hay libros en el inventario.")
        return

    print("\n====== INVENTARIO ======")
    for i, libro in enumerate(lista, 1):
        print(f"\n{i}. {libro['titulo']}")
        print(f"Autor: {libro['autor']}")
        print(f"Género: {libro['genero']}")
        print(f"Año: {libro['anio']}")
        print(f"Disponible: {'Sí' if libro['estado'] else 'No'}")
        print(f"Prestado: {'Sí' if libro['prestado'] else 'No'}")



# buscar libro

def buscar_libro():
    lista = cargar_libros()
    if not lista:
        print("No hay libros registrados.")
        return

    busqueda = input("Ingrese título o autor a buscar: ").lower()
    encontrados = [libro for libro in lista
                   if busqueda in libro['titulo'].lower() or busqueda in libro['autor'].lower()]

    if not encontrados:
        print("No se encontraron resultados.")
        return

    print("\nResultados encontrados:")
    for libro in encontrados:
        print(f"- {libro['titulo']} ({libro['autor']}) - {'Disponible' if libro['estado'] else 'Prestado'}")



# prestar libro

def prestar_libro():
    lista = cargar_libros()
    if not lista:
        print("No hay libros registrados.")
        return

    titulo = input("Ingrese el título del libro a prestar: ").lower()
    for libro in lista:
        if libro['titulo'].lower() == titulo:
            if libro['prestado']:
                print("El libro ya está prestado.")
                return
            libro['prestado'] = True
            libro['estado'] = False
            guardar_libros(lista)
            print(f"Libro '{libro['titulo']}' prestado correctamente.")
            return
    print("Libro no encontrado.")



# devolver libro

def devolver_libro():
    lista = cargar_libros()
    if not lista:
        print("No hay libros registrados.")
        return

    titulo = input("Ingrese el título del libro a devolver: ").lower()
    for libro in lista:
        if libro['titulo'].lower() == titulo:
            if not libro['prestado']:
                print("El libro no estaba prestado.")
                return
            libro['prestado'] = False
            libro['estado'] = True
            guardar_libros(lista)
            print(f"Libro '{libro['titulo']}' devuelto correctamente.")
            return
    print("Libro no encontrado.")



# generar reporte

def generar_reporte():
    lista = cargar_libros()
    total = len(lista)
    prestados = sum(1 for libro in lista if libro['prestado'])
    disponibles = total - prestados

    print("\n====== REPORTE ======")
    print(f"Total de libros: {total}")
    print(f"Prestados: {prestados}")
    print(f"Disponibles: {disponibles}")