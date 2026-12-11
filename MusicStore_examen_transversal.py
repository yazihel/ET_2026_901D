albumes= {
    "AL001": ["tierra y mar", "los porteños","rock", 2018, "sonidosur", True],
    "AL002": ["noche eterna", "dark room", "metal", 2020, "nightlabel", False],
    "AL003": ["Pop hits 2026", "varios", "pop", 2026, "globalbeats", False],
    "AL004": ["alma latina", "c.reyes", "sala", 2019, "ritmovivo", True],
    "AL005": ["Jazz en casa", "the blue trio", "jazz", 2021, "bluenote", False],
    "AL006": ["electronica 5.0", "dj phantom", "electronica", 2023, "wavesound", False], 
}


catalogo= {
    "AL001": [9990, 8],
    "AL002": [11990, 0],
    "AL003": [7990, 15],
    "AL004": [9990, 4],
    "AL005": [13990, 2],
    "AL006": [8990, 7],
}  


def leer_opcion():
    while True:
        try:
            opcion = int(input("Ingrese opcion: "))
            if 1 <= opcion <= 6:
                return opcion
        except ValueError:
            pass
        print("Debe seleccionar una opcion valida")


def validar_texto(texto):
    return texto.strip() != ""


def validar_sn(valor):
    return valor == "s" or valor == "n"


def buscar_codigo(diccionario, codigo):
    for clave in diccionario:
        if clave == codigo:
            return True
    return False


def total_copias(datos, stock, criterio):
    total = 0
    for codigo in datos:
        if datos[codigo][2].lower() == criterio.lower():
            total += stock[codigo][1]
    print("El total de copias disponibles es:", total)


def buscar_precio(datos, stock, minimo, maximo):
    resultados = []
    for codigo in stock:
        if minimo <= stock[codigo][0] <= maximo and stock[codigo][1] > 0:
            resultados.append(datos[codigo][0] + "--" + codigo)
    resultados.sort()
    if len(resultados) == 0:
        print("No hay albumes en ese rango de precio")
    else:
        print("Los albumes encontrados son:", resultados)


def actualizar_precio(stock, codigo, precio):
    if buscar_codigo(stock, codigo):
        stock[codigo][0] = precio
        return True
    return False


def agregar_album(datos, stock, codigo, ficha, precio, copias):
    if buscar_codigo(datos, codigo) or buscar_codigo(stock, codigo):
        return False
    datos[codigo] = ficha
    stock[codigo] = [precio, copias]
    return True


def eliminar_album(datos, stock, codigo):
    if buscar_codigo(datos, codigo) and buscar_codigo(stock, codigo):
        del datos[codigo]
        del stock[codigo]
        return True
    return False



while True:
    print("*****menu principl*****")
    print("1. Copias por genero")
    print("2. Busqueda de albumes por rango de precio")
    print("3. Actualizar precio de album")
    print("4. Agregar album")
    print("5. Eliminar album")
    print("6. Salir")
   
    opcion = leer_opcion()

    if opcion == 1:
        criterio = input("Ingrese genero a consultar: ").strip()
        total_copias(albumes, inventario, criterio)

    elif opcion == 2:
        while True:
            try:
                minimo = int(input("Ingrese precio minimo: "))
                maximo = int(input("Ingrese precio maximo: "))
                if 0 <= minimo <= maximo:
                    break
                print("Rango invalido")
            except ValueError:
                print("Debe ingresar valores enteros")
        buscar_precio(albumes, inventario, minimo, maximo)

    elif opcion == 3:
        seguir = "s"
        while seguir == "s":
            codigo = input("Ingrese codigo del album: ").strip().upper()
            try:
                precio = int(input("Ingrese nuevo precio: "))
                if precio <= 0:
                    print("Precio invalido")
                elif actualizar_precio(inventario, codigo, precio):
                    print("Precio actualizado")
                else:
                    print("El codigo no existe")
            except ValueError:
                print("Debe ingresar un entero")
            seguir = input("¿Desea actualizar otro precio (s/n)?: ").strip().lower()
            while not validar_sn(seguir):
                seguir = input("Ingrese s o n: ").strip().lower()

    elif opcion == 4:
        codigo = input("Ingrese codigo del album: ").strip().upper()
        if not validar_texto(codigo) or buscar_codigo(albumes, codigo):
            print("Codigo invalido o duplicado")
            continue

        titulo = input("Ingrese titulo: ").strip()
        if not validar_texto(titulo):
            print("Dato invalido: titulo")
            continue

        artista = input("Ingrese artista: ").strip()
        if not validar_texto(artista):
            print("Dato invalido: artista")
            continue

        genero = input("Ingrese genero: ").strip()
        if not validar_texto(genero):
            print("Dato invalido: genero")
            continue

        try:
            anio = int(input("Ingrese año de lanzamiento: "))
            if anio <= 0:
                print("Dato invalido: año de lanzamiento")
                continue
        except ValueError:
            print("Debe ingresar un valor entero para el año")
            continue

        sello = input("Ingrese sello discografico: ").strip()
        if not validar_texto(sello):
            print("Dato invalido: sello discografico")
            continue

        es_nacional = input("¿Es nacional? (s/n): ").strip().lower()
        if not validar_sn(es_nacional):
            print("Dato invalido: debe ingresar s o n")
            continue

        try:
            precio = int(input("Ingrese precio: "))
            copias = int(input("Ingrese copias: "))
        except ValueError:
            print("Debe ingresar valores enteros")
            continue

        if precio <= 0 or copias < 0:
            print("Precio o copias invalidos")
            continue

        ficha = [titulo, artista, genero, anio, sello, es_nacional == "s"]
        if agregar_album(albumes, inventario, codigo, ficha, precio, copias):
            print("Album agregado")
        else:
            print("Codigo duplicado")

    elif opcion == 5:
        codigo = input("Ingrese codigo del album: ").strip().upper()
        if eliminar_album(albumes, inventario, codigo):
            print("Album eliminado")
        else:
            print("El codigo no existe")

    else:
        print("Programa finalizado.")
        break