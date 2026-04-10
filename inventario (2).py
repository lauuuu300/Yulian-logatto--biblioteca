import json
from biblioteca import *

while True:
    print("=" * 50)
    print("GESTOR DE INVENTARIO PARA UNA BIBLIOTECA VIRTUAL")
    print("=" * 50)
    print("1. Registrar un nuevo libro")
    print("2. Ver el inventario de libros")
    print("3. Buscar un libro")
    print("4. Prestar un libro")
    print("5. Devolver un libro")
    print("6. Generar un reporte del inventario")
    print("7. Salir")
    print("=" * 50)

    opcion = input("Seleccione una opción: ")

    match opcion:
        case '1':
            registrar_libro()

        case '2':
            print("\n--- INVENTARIO ACTUAL ---")
            ver_inventario()

        case '3':
            print("\n--- BUSCAR LIBRO ---")
            buscar_libro()
        case '4':
            print("Prestar un libro...")
            buscar_libro()
        case '5':
            print("Devolver un libro...")
            devolver_libro()
        case '6':
            print("Generar un reporte del inventario...")
            generar_reporte()
        case '7':
            print("Saliendo del programa...")
            break

        case _:
            print("Opción no válida. Intente de nuevo.")