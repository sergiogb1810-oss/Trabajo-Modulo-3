from gestor_datos import(
    agregar_producto,       # Agrega un producto a la lista y su categoría al set
    listar_productos,       # Muestra todos los productos registrados
    actualizar_precio,      # Permite modificar el precio de un producto existente
    eliminar_producto       # Elimina un producto de la lista

)

from utilidades import mostrar_menu

productos = []                # lista
categorias = set()            # set (sin duplicados)
VERSION = ("1.0", "Estable")  # tupla

while True:
    mostrar_menu()  # Muestra el menú de opciones al usuario
    opcion = input("Seleccione una opción:")    # Solicita al usuario que seleccione una opción del menú


    if opcion == "1":   # Agregar un producto
        agregar_producto(productos,categorias)
    elif opcion == "2": # Listar todos los productos registrados
        listar_productos(productos)
    elif opcion == "3": # Actualizar el precio de un producto existente
        actualizar_precio(productos)
    elif opcion == "4": # Eliminar un producto del sistema
        eliminar_producto(productos)
    elif opcion == "5": # Salir del sistema
        print("Saliendo del sistema...")
        break
    else:
        print("Opción inválida")