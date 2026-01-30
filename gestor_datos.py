from validaciones import validar_texto, validar_precio

def agregar_producto(productos,categorias): # Función para agregar un producto al sistema
    nombre = input("Nombre del producto:")  # Solicita el nombre del producto al usuario
    if not validar_texto(nombre):   # Valida el nombre ingresado
        print("Nombre inválido")
        return  # Finaliza la función si el nombre no es válido
    
    precio = input("Precio:")   # Solicita el precio del producto
    if not validar_precio(precio):  # Valida el precio ingresado
        print("Precio inválido")
        return  # Finaliza la función si el nombre no es válido

    categoria = input("Categoría:")     # Solicita la categoría del producto

    productos.append({      # Agrega el producto a la lista como un diccionario
        "nombre": nombre,
        "precio": float(precio),    # Se convierte el precio a tipo float
        "categoria": categoria
    })

    categorias.add(categoria)   # Agrega la categoría al set (evita duplicados)
    print("Producto agregado correctamente")    # Mensaje de confirmación

def listar_productos(productos):    # Función para mostrar todos los productos registrados
    if not productos:   # Verifica si la lista está vacía
        print("No hay productos registrados")
        return
    
    for i, p in enumerate(productos,start=1):   # Recorre la lista mostrando cada producto numerado
        print(f"{i}. {p['nombre']} - ${p['precio']} ({p['categoria']})")

def actualizar_precio(productos):   # Función para actualizar el precio de un producto existente
        nombre = input("Producto a actualizar:")    # Solicita el nombre del producto a actualizar

        for p in productos: # Recorre la lista de productos

            if p["nombre"].lower()== nombre.lower():    # Compara los nombres sin distinguir mayúscula/minúsculas
                nuevo_precio = input("Nuevo precio:")
                if validar_precio(nuevo_precio):    # Valida el nuevo precio
                    p["precio"]= float(nuevo_precio)
                    print("Precio actualizado")
                else:
                    print("Precio inválido")
                return  # Sale de la función después de actualizar
            
        print("Producto no encontrado") # Si no se encuentra el producto


def eliminar_producto(productos):   # Función para eliminar un producto del sistema
        nombre = input("Producto a eliminar:")  # Solicita el nombre del producto a eliminar

        for p in productos: # Recorre la lista de productos
            if p["nombre"].lower() == nombre.lower():# Compara los nombres ignorando mayúscula/minúsculas
                productos.remove(p) # Elimina el producto de la lista
                print("Producto eliminado")
                return  # Finaliza la función
            
        print("Producto no encontrado") # Si el producto no existe


              
