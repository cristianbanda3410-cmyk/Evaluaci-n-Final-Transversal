peliculas = {
    'P101': ['Luz de Otoño', 'drama', 110, 'B', 'Español', False],
    'P102': ['Noche Neón', 'acción', 125, 'C', 'Ingles', True],
    'P103': ['Planeta Agua', 'documental', 90, 'A', 'Español', False],
    'P104': ['Risa Total', 'comedia', 105, 'A', 'Español', True],
    'P105': ['Código Zero', 'thriller', 118, 'C', 'Ingles', True],
    'P106': ['Viaje Lunar', 'ciencia ficción', 132, 'B', 'Ingles', False],
}

cartelera = {
    'P101': [5990, 40],
    'P102': [7990, 0],
    'P103': [4990, 25],
    'P104': [6990, 12],
    'P105': [8990, 8],
    'P106': [7490, 3],
}

def leer_opcion():
    while True:
        try:
            opcion = int(input("Ingrese opción: "))
            if 1 <= opcion <= 6:
                return opcion
            else:
                print("Debe seleccionar una opción válida")
        except ValueError:
            print("Debe seleccionar una opción válida")

def buscar_codigo(codigo_buscar, diccionario_peliculas):
    for codigo_actual in diccionario_peliculas:
        if codigo_actual.upper() == codigo_buscar.upper():
            return True
    return False

def cupos_genero(genero_buscar, diccionario_peliculas, diccionario_cartelera):
    total_cupos = 0
    for codigo_actual in diccionario_peliculas:
        lista_datos = diccionario_peliculas[codigo_actual]
        genero_pelicula = lista_datos[1]
        
        if genero_pelicula.upper() == genero_buscar.upper():
            if codigo_actual in diccionario_cartelera:
                total_cupos += diccionario_cartelera[codigo_actual][1]
                
    print(f"El total de cupos disponibles es: {total_cupos}")

def busqueda_precio(precio_minimo, precio_maximo, diccionario_peliculas, diccionario_cartelera):
    resultados = []
    for codigo_actual in diccionario_cartelera:
        datos_cartelera = diccionario_cartelera[codigo_actual]
        precio = datos_cartelera[0]
        cupos = datos_cartelera[1]
        
        if precio_minimo <= precio <= precio_maximo and cupos > 0:
            titulo = diccionario_peliculas[codigo_actual][0]
            resultados.append(f"{titulo}--{codigo_actual}")
            
    if len(resultados) > 0:
        resultados.sort()
        print(f"Las películas encontradas son: {resultados}")
    else:
        print("No hay películas en ese rango de precios.")

def actualizar_precio(codigo_buscar, nuevo_precio, diccionario_peliculas, diccionario_cartelera):
    if buscar_codigo(codigo_buscar, diccionario_peliculas):
        for codigo_actual in diccionario_cartelera:
            if codigo_actual.upper() == codigo_buscar.upper():
                diccionario_cartelera[codigo_actual][0] = nuevo_precio
                return True
    return False

def validar_codigo(codigo, diccionario_peliculas):
    texto_limpio = ""
    for caracter in codigo:
        if caracter != " " and caracter != "\t" and caracter != "\n":
            texto_limpio += caracter
            
    if texto_limpio == "":
        return False
        
    if buscar_codigo(codigo, diccionario_peliculas):
        return False
    return True

def validar_titulo(titulo):
    texto_limpio = ""
    for caracter in titulo:
        if caracter != " " and caracter != "\t" and caracter != "\n":
            texto_limpio += caracter
    if texto_limpio == "":
        return False
    return True

def validar_genero(genero):
    texto_limpio = ""
    for caracter in genero:
        if caracter != " " and caracter != "\t" and caracter != "\n":
            texto_limpio += caracter
    if texto_limpio == "":
        return False
    return True

def validar_duracion(duracion):
    if duracion > 0:
        return True
    return False

def validar_clasificacion(clasificacion):
    if clasificacion == 'A' or clasificacion == 'B' or clasificacion == 'C':
        return True
    return False

def validar_idioma(idioma):
    texto_limpio = ""
    for caracter in idioma:
        if caracter != " " and caracter != "\t" and caracter != "\n":
            texto_limpio += caracter
    if texto_limpio == "":
        return False
    return True

def validar_es_3d(texto_3d):
    if texto_3d.lower() == 's' or texto_3d.lower() == 'n':
        return True
    return False

def validar_precio(precio):
    if precio > 0:
        return True
    return False

def validar_cupos(cupos):
    if cupos >= 0:
        return True
    return False

def agregar_pelicula(codigo, titulo, genero, duracion, clasificacion, idioma, texto_3d, precio, cupos, diccionario_peliculas, diccionario_cartelera):
    if buscar_codigo(codigo, diccionario_peliculas):
        return False
        
    if texto_3d.lower() == 's':
        es_3d_booleano = True
    else:
        es_3d_booleano = False
    
    diccionario_peliculas[codigo] = [titulo, genero, duracion, clasificacion, idioma, es_3d_booleano]
    diccionario_cartelera[codigo] = [precio, cupos]
    return True

def eliminar_pelicula(codigo_buscar, diccionario_peliculas, diccionario_cartelera):
    if buscar_codigo(codigo_buscar, diccionario_peliculas):
        clave_exacta = ""
        for codigo_actual in diccionario_peliculas:
            if codigo_actual.upper() == codigo_buscar.upper():
                clave_exacta = codigo_actual
                break
                
        if clave_exacta != "":
            del diccionario_peliculas[clave_exacta]
            del diccionario_cartelera[clave_exacta]
            return True
    return False

def main():
    while True:
        print()
        print("========== MENÚ PRINCIPAL ==========")
        print("1. Cupos por género")
        print("2. Búsqueda de películas por rango de precio")
        print("3. Actualizar precio de película")
        print("4. Agregar película")
        print("5. Eliminar película")
        print("6. Salir")
        print("=====================================")
        print()
        
        opcion_seleccionada = leer_opcion()
        
        if opcion_seleccionada == 1:
            genero_ingresado = input("Ingrese género a consultar: ")
            cupos_genero(genero_ingresado, peliculas, cartelera)
            
        elif opcion_seleccionada == 2:
            while True:
                try:
                    precio_minimo = int(input("Ingrese precio mínimo: "))
                    precio_maximo = int(input("Ingrese precio máximo: "))
                    if precio_minimo >= 0 and precio_maximo >= 0 and precio_minimo <= precio_maximo:
                        break
                    else:
                        print("Debe ingresar valores enteros válidos (mínimo menor o igual al máximo y mayores a cero)")
                except ValueError:
                    print("Debe ingresar valores enteros")
            busqueda_precio(precio_minimo, precio_maximo, peliculas, cartelera)
            
        elif opcion_seleccionada == 3:
            while True:
                codigo_ingresado = input("Ingrese código de película: ")
                try:
                    nuevo_precio = int(input("Ingrese nuevo precio: "))
                    if nuevo_precio <= 0:
                        print("El precio debe ser un entero positivo.")
                        continue
                except ValueError:
                    print("Debe ingresar valores enteros")
                    continue
                
                if actualizar_precio(codigo_ingresado, nuevo_precio, peliculas, cartelera):
                    print("Precio actualizado")
                else:
                    print("El código no existe")
                    
                respuesta = input("¿Desea actualizar otro precio (s/n)?: ").lower()
                if respuesta != 's':
                    break
                    
        elif opcion_seleccionada == 4:
            codigo_ingresado = input("Ingrese código de película: ")
            if not validar_codigo(codigo_ingresado, peliculas):
                print("Error: Código inválido o ya existente.")
                continue
                
            titulo_ingresado = input("Ingrese título: ")
            if not validar_titulo(titulo_ingresado):
                print("Error: Título inválido.")
                continue
                
            genero_ingresado = input("Ingrese género: ")
            if not validar_genero(genero_ingresado):
                print("Error: Género inválido.")
                continue
                
            try:
                duracion_ingresada = int(input("Ingrese duración (minutos): "))
                if not validar_duracion(duracion_ingresada):
                    print("Error: Duración inválida.")
                    continue
            except ValueError:
                print("Error: Debe ingresar un número entero.")
                continue
                
            clasificacion_ingresada = input("Ingrese clasificación: ")
            if not validar_clasificacion(clasificacion_ingresada):
                print("Error: Clasificación inválida (Debe ser 'A', 'B' o 'C').")
                continue
                
            idioma_ingresado = input("Ingrese idioma: ")
            if not validar_idioma(idioma_ingresado):
                print("Error: Idioma inválido.")
                continue
                
            es_3d_ingresado = input("¿Es 3D? (s/n): ")
            if not validar_es_3d(es_3d_ingresado):
                print("Error: Respuesta inválida (s/n).")
                continue
                
            try:
                precio_ingresado = int(input("Ingrese precio: "))
                if not validar_precio(precio_ingresado):
                    print("Error: Precio inválido.")
                    continue
            except ValueError:
                print("Error: Debe ingresar un número entero.")
                continue
                
            try:
                cupos_ingresados = int(input("Ingrese cupos: "))
                if not validar_cupos(cupos_ingresados):
                    print("Error: Cupos inválidos.")
                    continue
            except ValueError:
                print("Error: Debe ingresar un número entero.")
                continue
                
            if agregar_pelicula(codigo_ingresado, titulo_ingresado, genero_ingresado, duracion_ingresada, clasificacion_ingresada, idioma_ingresado, es_3d_ingresado, precio_ingresado, cupos_ingresados, peliculas, cartelera):
                print("Película agregada")
            else:
                print("El código ya existe")
                
        elif opcion_seleccionada == 5:
            codigo_ingresado = input("Ingrese código de película que desea eliminar: ")
            if eliminar_pelicula(codigo_ingresado, peliculas, cartelera):
                print("Película eliminada")
            else:
                print("El código no existe")
                
        elif opcion_seleccionada == 6:
            print("Programa finalizado.")
            break

main()