# ================================================
# PRE-ENTREGA DE PROYECTO 10/23/2025 - SISTEMA DE GESTIÓN DE PRODUCTOS
# ================================================

# Requisito 1: Usar una lista para almacenar los productos.
# Cada producto será una sublista: [nombre, categoría, precio]
productos = []

# --- Funcionalidades ---

def agregar_producto():
    """Permite ingresar y validar los datos de un nuevo producto."""
    print("\n--- AGREGAR NUEVO PRODUCTO ---")
    
    # Requisito: Validar que el nombre no sea vacío
    while True:
        nombre = input("Ingrese el nombre del producto: ").strip().capitalize()
        if nombre:
            break
        else:
            print("❌ El nombre no puede estar vacío. Intente de nuevo.")
            
    # Requisito: Validar que la categoría no sea vacía
    while True:
        categoria = input("Ingrese la categoría del producto: ").strip().capitalize()
        if categoria:
            break
        else:
            print("❌ La categoría no puede estar vacía. Intente de nuevo.")

    # Requisito: Validar que el precio sea un número entero (sin centavos)
    while True:
        precio_str = input("Ingrese el precio del producto (sin centavos): ").strip()
        if precio_str.isdigit():
            precio = int(precio_str)
            break
        else:
            print("❌ El precio debe ser un número entero válido. Intente de nuevo.")
            
    # Almacena el producto como una sublista
    nuevo_producto = [nombre, categoria, precio]
    productos.append(nuevo_producto)
    print(f"\n✅ Producto '{nombre}' agregado correctamente.")

def visualizar_productos():
    """Muestra todos los productos registrados, numerados y legibles."""
    print("\n--- PRODUCTOS REGISTRADOS ---")
    
    if not productos: # Condicional: verifica si la lista está vacía
        print("ℹ️ No hay productos registrados aún.")
        return # Termina la función si no hay productos

    # Requisito: Usar un bucle 'for' para recorrer la lista
    # enumerate(productos) nos da el índice (i) y el valor (producto)
    for i, producto in enumerate(productos):
        # i + 1 es el número de posición legible para el usuario (empieza en 1)
        nombre = producto[0]
        categoria = producto[1]
        precio = producto[2]
        print(f"{i + 1}. Nombre: {nombre} | Categoría: {categoria} | Precio: ${precio}")
    print("-" * 35)

def buscar_productos():
    """Busca productos por nombre y muestra sus datos."""
    print("\n--- BUSCAR PRODUCTOS ---")
    
    if not productos:
        print("ℹ️ No hay productos para buscar.")
        return
        
    termino_busqueda = input("Ingrese el nombre del producto a buscar: ").strip().capitalize()
    
    coincidencias = []
    
    # Requisito: Usar bucle 'for' para recorrer la lista y condicional para la búsqueda
    for producto in productos:
        nombre = producto[0]
        # Condicional: Si el nombre del producto contiene el término de búsqueda
        if termino_busqueda in nombre:
            coincidencias.append(producto)
            
    if coincidencias:
        print(f"\n✅ Se encontraron {len(coincidencias)} producto(s) con '{termino_busqueda}':")
        # Mostrar los resultados de forma ordenada y legible
        for i, producto in enumerate(coincidencias):
            nombre = producto[0]
            categoria = producto[1]
            precio = producto[2]
            print(f"{i + 1}. Nombre: {nombre} | Categoría: {categoria} | Precio: ${precio}")
    else:
        # Requisito: Informar si no hay coincidencias
        print(f"\n❌ No se encontraron productos con el nombre '{termino_busqueda}'.")

def eliminar_producto():
    """Permite eliminar un producto por su número de posición."""
    visualizar_productos() # Muestra la lista con números para que el usuario elija
    
    if not productos:
        return # Sale si no hay productos
        
    # Requisito: Usar un bucle 'while' y validación para el número de posición
    while True:
        posicion_str = input("\nIngrese el número (posición) del producto a eliminar (o '0' para cancelar): ").strip()
        
        if posicion_str == '0':
            print("🛑 Eliminación cancelada.")
            return

        if posicion_str.isdigit():
            posicion = int(posicion_str) - 1 # Se resta 1 porque las listas de Python empiezan en índice 0
            
            # Condicional: Verifica si la posición es válida
            if 0 <= posicion < len(productos):
                # Elimina el producto usando el método pop() de la lista
                producto_eliminado = productos.pop(posicion) 
                print(f"\n✅ Producto '{producto_eliminado[0]}' (posición {posicion + 1}) eliminado correctamente.")
                break
            else:
                print(f"❌ Posición inválida. Ingrese un número entre 1 y {len(productos)}.")
        else:
            print("❌ Entrada inválida. Por favor, ingrese un número.")


# --- Función Principal (Menú) ---

def mostrar_menu():
    """Muestra el menú de opciones."""
    print("\n" + "=" * 40)
    print("  SISTEMA DE GESTIÓN BÁSICA DE PRODUCTOS")
    print("=" * 40)
    print("1. ➕ Agregar productos")
    print("2. 📋 Visualizar productos registrados")
    print("3. 🔍 Buscar productos por nombre")
    print("4. 🗑️ Eliminar productos (por posición)")
    print("5. 🚪 Salir")
    print("-" * 40)

def main():
    """Función principal que ejecuta el programa y el menú."""
    
    # Requisito: El programa debe continuar funcionando hasta que se elija 'Salir'
    # Se usa un bucle 'while True' infinito y se sale con 'break' cuando el usuario lo pida.
    while True:
        mostrar_menu()
        
        opcion = input("Seleccione una opción (1-5): ").strip()
        
        # Requisito: Utilizar condicionales para gestionar las opciones
        if opcion == '1':
            agregar_producto()
        elif opcion == '2':
            visualizar_productos()
        elif opcion == '3':
            buscar_productos()
        elif opcion == '4':
            eliminar_producto()
        elif opcion == '5':
            print("\n👋 ¡Gracias por usar el Sistema de Gestión! Saliendo del programa.")
            break # Sale del bucle 'while True' y finaliza el programa
        else:
            # Requisito: Validar entradas incorrectas
            print("❌ Opción inválida. Por favor, seleccione un número del 1 al 5.")
            
# Ejecutar la función principal para que el programa inicie
if __name__ == "__main__":
    main()