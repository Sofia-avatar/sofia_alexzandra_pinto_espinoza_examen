
def leer_opcion():

    opcionValida = False
    opcion = 0

    while opcionValida == False:

        print("\n========== MENÚ PRINCIPAL ==========")
        print("1. Unidades por categoría")
        print("2. Búsqueda de herramientas por rango de precio")
        print("3. Actualizar precio de herramienta")
        print("4. Agregar herramienta")
        print("5. Eliminar herramienta")
        print("6. Salir")
        print("=====================================")

        try:
            opcion = int(input("Ingrese opción: "))

            if opcion >= 1 and opcion <= 6:
                opcionValida = True
            else:
                print("Debe seleccionar una opción válida")

        except ValueError:
            print("Debe seleccionar una opción válida")

    return opcion


def unidades_categoria(herramientas, bodega, categoria):

    totalUnidades = 0
    categoria = categoria.lower().strip()

    for codigoHerramienta in herramientas:

        categoriaHerramienta = herramientas[codigoHerramienta][1].lower()

        if categoriaHerramienta == categoria:
            totalUnidades = totalUnidades + bodega[codigoHerramienta][1]

    print("\nEl total de unidades disponibles es:", totalUnidades)


def busqueda_precio(herramientas, bodega, p_min, p_max):

    listaHerramientas = []

    for codigoHerramienta in bodega:

        precioHerramienta = bodega[codigoHerramienta][0]
        unidadesDisponibles = bodega[codigoHerramienta][1]

        if precioHerramienta >= p_min and precioHerramienta <= p_max and unidadesDisponibles != 0:

            nombreHerramienta = herramientas[codigoHerramienta][0]

            listaHerramientas.append(nombreHerramienta + "--" + codigoHerramienta)

    listaHerramientas.sort(key=lambda herramienta: herramienta.split("--")[0].lower())

    if len(listaHerramientas) > 0:
        print("\nLas herramientas encontradas son:", listaHerramientas)
    else:
        print("\nNo hay herramientas en ese rango de precios.")


def buscar_codigo(diccionario, codigo):

    for codigoHerramienta in diccionario:

        if codigoHerramienta == codigo:
            return True

    return False


def actualizar_precio(bodega, codigo, nuevoPrecio):

    if buscar_codigo(bodega, codigo) == True:
        bodega[codigo][0] = nuevoPrecio
        return True
    else:
        return False


def validar_codigo(codigo):

    if codigo.strip() != "":
        return True
    else:
        return False


def validar_nombre(nombre):

    if nombre.strip() != "":
        return True
    else:
        return False


def validar_categoria(categoria):

    if categoria.strip() != "":
        return True
    else:
        return False


def validar_subcategoria(subcategoria):

    if subcategoria.strip() != "":
        return True
    else:
        return False


def validar_marca(marca):

    if marca.strip() != "":
        return True
    else:
        return False


def validar_pais_origen(pais_origen):

    if pais_origen.strip() != "":
        return True
    else:
        return False


def validar_es_electrica(es_electrica):

    if es_electrica.lower() == "s" or es_electrica.lower() == "n":
        return True
    else:
        return False


def validar_precio(precio):

    if precio > 0:
        return True
    else:
        return False


def validar_unidades(unidades):

    if unidades >= 0:
        return True
    else:
        return False


def agregar_herramienta(herramientas, bodega, codigo, nombre, categoria, subcategoria, marca, pais_origen, es_electrica, precio, unidades):

    if buscar_codigo(herramientas, codigo) == True:
        return False

    herramientas[codigo] = [
        nombre,
        categoria,
        subcategoria,
        marca,
        pais_origen,
        es_electrica
    ]

    bodega[codigo] = [precio, unidades]

    return True


def eliminar_herramienta(herramientas, bodega, codigo):

    if buscar_codigo(herramientas, codigo) == True:
        del herramientas[codigo]
        del bodega[codigo]
        return True
    else:
        return False


herramientas = {

    "H001": ["Taladro Percutor", "electrica", "taladro", "Bosch", "Alemania", True],

    "H002": ["Martillo Carpintero", "manual", "martillo", "Stanley", "USA", False],

    "H003": ["Sierra Circular", "electrica", "sierra", "DeWalt", "USA", True],

    "H004": ["Nivel Laser", "medicion", "nivel", "Leica", "Suiza", True],

    "H005": ["Juego Llaves", "manual", "llave", "Tramontina", "Brasil", False],

    "H006": ["Lijadora Orbital", "electrica", "lijadora", "Makita", "Japon", True]

}


bodega = {

    "H001": [89990, 8],

    "H002": [12990, 15],

    "H003": [149990, 3],

    "H004": [199990, 0],

    "H005": [34990, 6],

    "H006": [79990, 4]

}


programaActivo = True

while programaActivo == True:

    opcion = leer_opcion()

    if opcion == 1:

        categoria = input("\nIngrese categoría a consultar: ")

        unidades_categoria(herramientas, bodega, categoria)


    elif opcion == 2:

        preciosValidos = False

        while preciosValidos == False:

            try:

                precioMinimo = int(input("\nIngrese precio mínimo: "))

                precioMaximo = int(input("Ingrese precio máximo: "))

                if precioMinimo >= 0 and precioMaximo >= 0 and precioMinimo <= precioMaximo:
                    preciosValidos = True
                else:
                    print("El precio mínimo debe ser mayor o igual a cero y menor o igual al precio máximo")

            except ValueError:

                print("Debe ingresar valores enteros")

        busqueda_precio(herramientas, bodega, precioMinimo, precioMaximo)


    elif opcion == 3:

        continuarActualizacion = "s"

        while continuarActualizacion == "s":

            codigo = input("\nIngrese código de la herramienta: ").strip().upper()

            precioValido = False

            while precioValido == False:

                try:

                    nuevoPrecio = int(input("Ingrese nuevo precio: "))

                    if validar_precio(nuevoPrecio) == True:
                        precioValido = True
                    else:
                        print("El precio debe ser un número entero mayor que cero")

                except ValueError:

                    print("Debe ingresar un valor entero")

            resultadoActualizacion = actualizar_precio(bodega, codigo, nuevoPrecio)

            if resultadoActualizacion == True:
                print("Precio actualizado")
            else:
                print("El código no existe")

            respuestaActualizacion = input("\n¿Desea actualizar otro precio (s/n)?: ").strip().lower()

            while respuestaActualizacion != "s" and respuestaActualizacion != "n":

                print("Debe ingresar s o n")

                respuestaActualizacion = input("¿Desea actualizar otro precio (s/n)?: ").strip().lower()

            continuarActualizacion = respuestaActualizacion


    elif opcion == 4:

        registroValido = True

        codigo = input("\nIngrese código: ").strip().upper()
        nombre = input("Ingrese nombre: ").strip()
        categoria = input("Ingrese categoría: ").strip()
        subcategoria = input("Ingrese subcategoría: ").strip()
        marca = input("Ingrese marca: ").strip()
        paisOrigen = input("Ingrese país de origen: ").strip()
        esElectrica = input("¿Es eléctrica? (s/n): ").strip().lower()

        if validar_codigo(codigo) == False:
            print("El código no puede estar vacío")
            registroValido = False

        if validar_nombre(nombre) == False:
            print("El nombre no puede estar vacío")
            registroValido = False

        if validar_categoria(categoria) == False:
            print("La categoría no puede estar vacía")
            registroValido = False

        if validar_subcategoria(subcategoria) == False:
            print("La subcategoría no puede estar vacía")
            registroValido = False

        if validar_marca(marca) == False:
            print("La marca no puede estar vacía")
            registroValido = False

        if validar_pais_origen(paisOrigen) == False:
            print("El país de origen no puede estar vacío")
            registroValido = False

        if validar_es_electrica(esElectrica) == False:
            print("Debe ingresar 's' o 'n'")
            registroValido = False

        precio = 0
        precioValido = False

        try:

            precio = int(input("Ingrese precio: "))

            if validar_precio(precio) == True:
                precioValido = True
            else:
                print("El precio debe ser un número entero mayor que cero")
                registroValido = False

        except ValueError:

            print("Debe ingresar un valor entero para el precio")
            registroValido = False

        unidades = 0
        unidadesValidas = False

        try:

            unidades = int(input("Ingrese unidades: "))

            if validar_unidades(unidades) == True:
                unidadesValidas = True
            else:
                print("Las unidades deben ser mayores o iguales a cero")
                registroValido = False

        except ValueError:

            print("Debe ingresar un valor entero para las unidades")
            registroValido = False

        if registroValido == True and precioValido == True and unidadesValidas == True:

            if esElectrica == "s":
                esElectrica = True
            else:
                esElectrica = False

            resultadoAgregar = agregar_herramienta(
                herramientas,
                bodega,
                codigo,
                nombre,
                categoria,
                subcategoria,
                marca,
                paisOrigen,
                esElectrica,
                precio,
                unidades
            )

            if resultadoAgregar == True:
                print("Herramienta agregada")
            else:
                print("El código ya existe")


    elif opcion == 5:

        codigo = input("\nIngrese código de la herramienta: ").strip().upper()

        resultadoEliminar = eliminar_herramienta(
            herramientas,
            bodega,
            codigo
        )

        if resultadoEliminar == True:
            print("Herramienta eliminada")
        else:
            print("El código no existe")


    elif opcion == 6:

        print("\nPrograma finalizado.")

        programaActivo = False
