def validar_texto(texto):   # Función quen valida textos ingresados por el usuario
    return texto.strip()!=""# Strip() elimina espacios al inicio y al final
                            # Se verifica que el texto no esté vacío
def validar_precio(precio): # Función que valida el precio ingresado por el usuario
    try:
        precio=float(precio)# Intenta convertir el valor ingresado a tipo float
        return precio > 0   # Retorna True solo si el precio es mayor que cero
    except ValueError:
        return False        # Si la conversión falla (no es un número), retorna false