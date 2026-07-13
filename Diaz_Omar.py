def validar_texto(valor):
    return valor.strip() != ""
def validar_clasificacion(clas):
    return clas.upper() in ["E", "T", "M"]
def validar_multiplayer(valor):
    v = valor.lower()
    return v == 's' or v == 'n'
def validar_precio(precio):
    return precio > 0
def validar_stock(stock):
    return stock >= 0
def validar_codigo(codigo):
    return codigo.strip() != ""
def buscar_codigo(codigo, juegos):
    for c in juegos:
        if c.lower() == codigo.lower():
            return True
    return False
def stock_plataforma(plataforma, juegos, inventario):
    total = 0
    for codigo in juegos:
        plat = juegos[codigo][1]
        if plat.lower() == plataforma.lower():
            total += inventario[codigo][1]
    print(f"El total de stock disponible es: {total}")
def busqueda_precio(p_min, p_max, juegos, inventario):
    encontrados = []
    for codigo in juegos:
        precio = inventario[codigo][0]
        stock = inventario[codigo][1]
        if precio >= p_min and precio <= p_max and stock > 0:
            titulo = juegos[codigo][0]
            encontrados.append(titulo + "--" + codigo)
    if len(encontrados) == 0:
        print("No hay juegos en ese rango de precios")
        return
    encontrados.sort()
    print("Los juegos encontrados son:")
    print(encontrados)
def actualizar_precio(codigo, nuevo_precio, inventario, juegos):
    codigo_up = codigo.upper()
    if not buscar_codigo(codigo_up, juegos):
        return False
    inventario[codigo_up][0] = nuevo_precio
    return True
def agregar_juego(codigo, titulo, plataforma, genero, clasificacion, multiplayer_bool, editor, precio, stock, juegos, inventario):
    codigo_up = codigo.upper()
    if buscar_codigo(codigo_up, juegos):
        return False
    juegos[codigo_up] = [titulo, plataforma, genero, clasificacion, multiplayer_bool, editor]
    inventario[codigo_up] = [precio, stock]
    return True
def eliminar_juego(codigo, juegos, inventario):
    codigo_up = codigo.upper()
    if not buscar_codigo(codigo_up, juegos):
        return False
    del juegos[codigo_up]
    del inventario[codigo_up]
    return True
def mostrar_menu():
    print()
    print("===== MENÚ PRINCIPAL =====")
    print("1. Stock por plataforma")
    print("2. Búsqueda de juegos por rango de precio")
    print("3. Actualizar precio de juego")
    print("4. Agregar juego")
    print("5. Eliminar juego")
    print("6. Salir")
def leer_opcion():
    try:
        opcion = int(input("Ingrese opción: "))
        if opcion not in [1,2,3,4,5,6]:
            return 0
        return opcion
    except ValueError:
        return 0
juegos = {}
inventario = {}
while True:
    mostrar_menu()
    opcion = leer_opcion()
    if opcion == 1:
        plataforma = input("Ingrese plataforma a consultar: ")
        stock_plataforma(plataforma, juegos, inventario)
    elif opcion == 2:
        try:
            p_min = int(input("Ingrese precio mínimo: "))
            p_max = int(input("Ingrese precio máximo: "))
            if p_min < 0 or p_max < 0 or p_min > p_max:
                print("Debe ingresar valores enteros válidos")
                continue
        except ValueError:
            print("Debe ingresar valores enteros")
            continue
        busqueda_precio(p_min, p_max, juegos, inventario)
    elif opcion == 3:
        respuesta = 's'
        while respuesta == 's':
            codigo = input("Ingrese código del juego: ")
            try:
                nuevo_precio = int(input("Ingrese nuevo precio: "))
                if not validar_precio(nuevo_precio):
                    print("Nuevo precio inválido")
                    continue
            except ValueError:
                print("Precio inválido")
                continue
            if actualizar_precio(codigo, nuevo_precio, inventario, juegos):
                print("Precio actualizado")
            else:
                print("El código no existe")
            respuesta = input("¿Desea actualizar otro precio (s/n)? ")
    elif opcion == 4:
        codigo = input("Ingrese código del juego: ")
        if not validar_codigo(codigo):
            print("Código inválido")
            continue
        titulo = input("Ingrese título: ")
        if not validar_texto(titulo):
            print("Título inválido")
            continue
        plataforma = input("Ingrese plataforma: ")
        if not validar_texto(plataforma):
            print("Plataforma inválida")
            continue
        genero = input("Ingrese género: ")
        if not validar_texto(genero):
            print("Género inválido")
            continue
        clasificacion = input("Ingrese clasificación (E/T/M): ")
        if not validar_clasificacion(clasificacion):
            print("Clasificación inválida")
            continue
        multiplayer = input("¿Es multiplayer? (s/n): ")
        if not validar_multiplayer(multiplayer):
            print("Valor multiplayer inválido")
            continue
        multiplayer_bool = (multiplayer.lower() == 's')
        editor = input("Ingrese editor: ")
        if not validar_texto(editor):
            print("Editor inválido")
            continue
        try:
            precio = int(input("Ingrese precio: "))
            if not validar_precio(precio):
                print("Precio inválido")
                continue
        except ValueError:
            print("Precio inválido")
            continue
        try:
            stock = int(input("Ingrese stock: "))
            if not validar_stock(stock):
                print("Stock inválido")
                continue
        except ValueError:
            print("Stock inválido")
            continue
        if agregar_juego(codigo, titulo, plataforma, genero, clasificacion, multiplayer_bool, editor, precio, stock, juegos, inventario):
            print("Juego agregado")
        else:
            print("El código ya existe")
    elif opcion == 5:
        codigo = input("Ingrese código del juego a eliminar: ")
        if eliminar_juego(codigo, juegos, inventario):
            print("Juego eliminado")
        else:
            print("El código no existe")
    elif opcion == 6:
        print("Programa finalizado")
        break
    else:
        print("Debe seleccionar una opción válida")