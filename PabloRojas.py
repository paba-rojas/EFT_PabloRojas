#Sistema StyleShop

#funcion validar textos
def validar_texto(texto):
    if texto.strip() == "":
        return False
    else:
        return True

#funcion validar enteros mayor 0
def validar_entero_mayor_cero(numero):
    if numero > 0:
        return True
    else:
        return False

#funcion validar enteros mayores o iguales a cero
def validar_entero_mayor_igual_cero(numero):
    if numero >= 0:
        return True
    else:
        return False

#funcion validar respuesta s/n
def validar_opcion_sn(opcion):
    opcion_limpia = opcion.strip().lower()
    if opcion_limpia == "s" or opcion_limpia == "n":
        return True
    else:
        return False

#Proceso, funciones de bsuqueda y control

#buscar existencia de un código
def buscar_codigo(codigo, prendas):
    codigo_limpio = codigo.strip().upper()
    if codigo_limpio in prendas:
        return True
    else:
        return False

#funcion para mostrar el menu
def mostrar_menu():
    print("\n========== MENÚ PRINCIPAL ==========")
    print("1. Unidades por categoría")
    print("2. Búsqueda de prendas por rango de precio")
    print("3. Actualizar precio de prenda")
    print("4. Agregar prenda")
    print("5. Eliminar prenda")
    print("6. Salir")
    print("=====================================")

#leer opcion del menu
def leer_opcion():
    opcion = 0
    while opcion < 1 or opcion > 6:
        try:
            opcion = int(input("Ingrese opcion: "))
            if opcion < 1 or opcion > 6:
                print("Debe seleccionar una opcion valida")
        except ValueError:
            print("Debe seleccionar una opcion valida")
            opcion = 0
    return opcion



#opcion 1, cantidad unidades por categoria
def unidades_categoria(categoria, prendas, bodega):
    categoria_buscada = categoria.strip().lower()
    total_unidades = 0
    
    for codigo in prendas:
        categoria_prenda = prendas[codigo][1].lower()
        if categoria_prenda == categoria_buscada:
            unidades_disponibles = bodega[codigo][1]
            total_unidades = total_unidades + unidades_disponibles            
    print(f"El total de unidades disponibles es: {total_unidades}")


#opcion 2, busqueda por rango de precio
def busqueda_precio(p_min, p_max, prendas, bodega):
    lista_resultados = []
    
    for codigo in bodega:
        precio_actual = bodega[codigo][0]   
        unidades_actual = bodega[codigo][1]  
        
        if p_min <= precio_actual <= p_max and unidades_actual > 0:
            nombre_prenda = prendas[codigo][0] 
            item_formateado = f"{nombre_prenda}--{codigo}"
            lista_resultados.append(item_formateado)
            
    #ordenar alfabeticamente
    lista_resultados.sort()
    
    if len(lista_resultados) == 0:
        print("No hay prendas en ese rango de precios.")
    else:
        print(f"Las prendas encontradas son: {lista_resultados}")


#opcion 3, actualizar precio de prenda
def actualizar_precio(codigo, nuevo_precio, prendas, bodega):
    if buscar_codigo(codigo, prendas) == True:
        codigo_clave = codigo.strip().upper()
        #actualizar precio en bodega
        bodega[codigo_clave][0] = nuevo_precio
        return True
    else:
        return False


#opcion 4, agregar prenda
def agregar_prenda(codigo, nombre, categoria, talla, color, material, es_unisex, precio, unidades, prendas, bodega):
    codigo_clave = codigo.strip().upper()
    if buscar_codigo(codigo_clave, prendas) == True:
        return False
        
    #agregar al diccionario prendas
    prendas[codigo_clave] = [
        nombre.strip(),
        categoria.strip(),
        talla.strip(),
        color.strip(),
        material.strip(),
        es_unisex
    ]
    
    #agregar al diccionario bodega
    bodega[codigo_clave] = [precio, unidades]
    return True


#opcion 5, eliminar una prenda
def eliminar_prenda(codigo, prendas, bodega):
    if buscar_codigo(codigo, prendas) == True:
        codigo_clave = codigo.strip().upper()
        prendas.pop(codigo_clave)
        bodega.pop(codigo_clave)
        return True
    else:
        return False

#programa principal
def main():
    #agregar diccionarios
    prendas = {
        'S001': ['Polera Basica', 'polera', 'M', 'negro', 'algodon', True],
        'S002': ['Jeans Slim', 'pantalon', 'L', 'azul', 'denim', False],
        'S003': ['Chaqueta Urban', 'chaqueta', 'M', 'gris', 'poliester', True],
        'S004': ['Vestido Sol', 'vestido', 'S', 'rojo', 'lino', False],
        'S005': ['Poleron Cozy', 'poleron', 'XL', 'verde', 'algodon', True],
        'S006': ['Camisa Formal', 'camisa', 'M', 'blanco', 'algodon', False]
    }

    bodega = {
        'S001': [7990, 12],
        'S002': [19990, 0],
        'S003': [29990, 3],
        'S004': [24990, 6],
        'S005': [17990, 8],
        'S006': [14990, 2]
    }
    opcion = 0
    
    while opcion != 6:
        mostrar_menu()
        opcion = leer_opcion()

        #opcion1
        if opcion == 1:
            cat_input = input("Ingrese categoría a consultar: ")
            unidades_categoria(cat_input, prendas, bodega)

        #opcion2
        elif opcion == 2:
            reintentar_precios = True
            while reintentar_precios:
                try:
                    p_min = int(input("Ingrese precio mínimo: "))
                    p_max = int(input("Ingrese precio máximo: "))
                    
                    if p_min >= 0 and p_max >= 0 and p_min <= p_max:
                        busqueda_precio(p_min, p_max, prendas, bodega)
                        reintentar_precios = False 
                    else:
                        print("ERROR: Los valores deben ser mayores o iguales a cero y el mínimo menor o igual al máximo.")
                except ValueError:
                    print("Debe ingresar valores enteros")

        #opcion 3
        elif opcion == 3:
            continuar = "s"
            while continuar == "s":
                codigo_input = input("Ingrese código de la prenda: ")
                
                try:
                    nuevo_precio = int(input("Ingrese nuevo precio: "))
                    if validar_entero_mayor_cero(nuevo_precio) == True:
                        if actualizar_precio(codigo_input, nuevo_precio, prendas, bodega) == True:
                            print("Precio actualizado")
                        else:
                            print("El código no existe")
                    else:
                        print("ERROR: El precio debe ser un entero positivo.")
                except ValueError:
                    print("ERROR: Debe ingresar un número entero válido.")

                preguntar = True
                while preguntar:
                    respuesta = input("\n¿Desea actualizar otro precio (s/n)?: ").strip().lower()
                    if validar_opcion_sn(respuesta) == True:
                        continuar = respuesta
                        preguntar = False
                    else:
                        print("Ingrese únicamente 's' o 'n'.")

        #opcion 4
        elif opcion == 4:
            codigo = input("Ingrese código de la prenda: ")
            if validar_texto(codigo) == False:
                print("ERROR: El código no puede estar vacío.")
                continue
            if buscar_codigo(codigo, prendas) == True:
                print("El código ya existe")
                continue

            nombre = input("Ingrese nombre: ")
            if validar_texto(nombre) == False:
                print("ERROR: El nombre no puede estar vacío.")
                continue

            categoria = input("Ingrese categoría: ")
            if validar_texto(categoria) == False:
                print("ERROR: La categoría no puede estar vacía.")
                continue

            talla = input("Ingrese talla: ")
            if validar_texto(talla) == False:
                print("ERROR: La talla no puede estar vacía.")
                continue

            color = input("Ingrese color: ")
            if validar_texto(color) == False:
                print("ERROR: El color no puede estar vacío.")
                continue

            material = input("Ingrese material: ")
            if validar_texto(material) == False:
                print("ERROR: El material no puede estar vacío.")
                continue

            es_unisex_input = input("¿Es unisex? (s/n): ")
            if validar_opcion_sn(es_unisex_input) == False:
                print("ERROR: Debe responder únicamente con 's' o 'n'.")
                continue
            es_unisex = True if es_unisex_input.strip().lower() == "s" else False

            try:
                precio = int(input("Ingrese precio: "))
                if validar_entero_mayor_cero(precio) == False:
                    print("ERROR: El precio debe ser un entero positivo mayor que cero.")
                    continue
            except ValueError:
                print("ERROR: El precio debe ser un número entero válido.")
                continue

            try:
                unidades = int(input("Ingrese unidades: "))
                if validar_entero_mayor_igual_cero(unidades) == False:
                    print("ERROR: Las unidades deben ser un entero mayor o igual a cero.")
                    continue
            except ValueError:
                print("ERROR: Las unidades deben ser un número entero válido.")
                continue

            #se registra pasando los filtros de validacion
            if agregar_prenda(codigo, nombre, categoria, talla, color, material, es_unisex, precio, unidades, prendas, bodega) == True:
                print("Prenda agregada")
            else:
                print("El código ya existe")

        #opcion 5
        elif opcion == 5:
            codigo_eliminar = input("Ingrese el código de la prenda a eliminar: ")
            if eliminar_prenda(codigo_eliminar, prendas, bodega) == True:
                print("Prenda eliminada")
            else:
                print("El código no existe")

        #opcion 6 y finalizar el programa
        elif opcion == 6:
            print("Programa finalizado.")

























