# =====================================================================
# DICCIONARIOS INICIALES 
# =====================================================================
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

# =====================================================================
# FUNCIONES DE LAS OPCIONES PRINCIPALES
# =====================================================================

def unidades_categoria(categoria):
    """Opción 1: Suma y muestra las unidades totales de una categoría."""
    total_unidades = 0
    cat_buscada = categoria.strip().lower()
    
    for cod, datos in prendas.items():
        cat_prenda = datos[1].strip().lower()
        if cat_prenda == cat_buscada:
            # Buscamos el stock en el diccionario bodega usando el mismo código
            if cod in bodega:
                total_unidades += bodega[cod][1]
                
    print(f"El total de unidades disponibles es: {total_unidades}")


def busqueda_precio(p_min, p_max):
    """Opción 2: Busca prendas en un rango de precio con stock > 0."""
    resultados = []
    
    for cod, datos_bodega in bodega.items():
        precio = datos_bodega[0]
        unidades = datos_bodega[1]
        
        if p_min <= precio <= p_max and unidades > 0:
            if cod in prendas:
                nombre_prenda = prendas[cod][0]
                # Formato solicitado: "Nombre--Código"
                resultados.append(f"{nombre_prenda}--{cod}")
                
    if len(resultados) == 0:
        print("No hay prendas en ese rango de precios.")
    else:
        # Se ordenan alfabéticamente por el nombre
        resultados.sort()
        print(f"Las prendas encontradas son: {resultados}")


def actualizar_precio(codigo, nuevo_precio):
    """Opción 3: Actualiza el precio si el código existe (no distingue mayúsculas)."""
    cod_buscado = codigo.strip().upper()
    
    # Buscamos la clave real en la bodega sin importar mayúsculas/minúsculas
    for cod_real in bodega.keys():
        if cod_real.upper() == cod_buscado:
            bodega[cod_real][0] = nuevo_precio
            return True
            
    return False


def agregar_prenda(codigo, nombre, categoria, talla, color, material, es_unisex, precio, unidades):
    """Opción 4: Registra la prenda en ambos diccionarios si el código no existe."""
    cod_llave = codigo.strip().upper()
    
    # Verificar si ya existe el código (sin distinguir mayúsculas)
    for cod_real in prendas.keys():
        if cod_real.upper() == cod_llave:
            return False
            
    # Si no existe, se agrega a 'prendas'
    prendas[codigo] = [nombre, categoria, talla, color, material, es_unisex]
    # Se agrega a 'bodega'
    bodega[codigo] = [precio, unidades]
    return True


def eliminar_prenda(codigo):
    """Opción 5: Elimina la prenda de ambos diccionarios si existe."""
    cod_buscado = codigo.strip().upper()
    cod_encontrado = None
    
    for cod_real in prendas.keys():
        if cod_real.upper() == cod_buscado:
            cod_encontrado = cod_real
            break
            
    if cod_encontrado is not None:
        del prendas[cod_encontrado]
        del bodega[cod_encontrado]
        return True
        
    return False

# =====================================================================
# FUNCIONES INDEPENDIENTES DE VALIDACIÓN (Opción 4)
# =====================================================================

def validar_codigo(codigo):
    if codigo.strip() == "":
        return False
    # Validamos que no exista ya en los diccionarios (sin importar mayúsculas)
    for cod_real in prendas.keys():
        if cod_real.upper() == codigo.strip().upper():
            return False
    return True

def validar_nombre(nombre):
    return nombre.strip() != ""

def validar_categoria(categoria):
    return categoria.strip() != ""

def validar_talla(talla):
    return talla.strip() != ""

def validar_color(color):
    return color.strip() != ""

def validar_material(material):
    return material.strip() != ""

def validar_es_unisex(es_unisex):
    valor = es_unisex.strip().lower()
    return valor == 's' or valor == 'n'

def validar_precio(precio):
    return precio > 0

def validar_unidades(unidades):
    return unidades >= 0


# =====================================================================
# PROGRAMA PRINCIPAL (Menú e Interacción)
# =====================================================================

activo = True

while activo:
    print("\n========== MENÚ PRINCIPAL ==========")
    print("1. Unidades por categoría")
    print("2. Búsqueda de prendas por rango de precio")
    print("3. Actualizar precio de prenda")
    print("4. Agregar prenda")
    print("5. Eliminar prenda")
    print("6. Salir")
    print("=====================================")
    
    opcion = input("Ingrese opción: ").strip()
    
    if opcion == "1":
        cat_ingresada = input("Ingrese categoría a consultar: ")
        unidades_categoria(cat_ingresada)
        
    elif opcion == "2":
        # Bucle para validar que los precios ingresados sean enteros correctos
        while True:
            try:
                p_min = int(input("Ingrese precio mínimo: "))
                p_max = int(input("Ingrese precio máximo: "))
                
                if p_min >= 0 and p_max >= 0 and p_min <= p_max:
                    busqueda_precio(p_min, p_max)
                    break
                else:
                    print("Error: Los valores deben ser mayores a cero y el mínimo menor o igual al máximo.")
            except ValueError:
                print("Debe ingresar valores enteros")
                
    elif opcion == "3":
        procesar_actualizacion = True
        while procesar_actualizacion:
            cod_prenda = input("Ingrese código de la prenda: ")
            
            # Validación del nuevo precio
            try:
                n_precio = int(input("Ingrese nuevo precio: "))
                if n_precio > 0:
                    # Llamada a la función solicitada
                    exito = actualizar_precio(cod_prenda, n_precio)
                    if exito:
                        print("Precio actualizado")
                    else:
                        print("El código no existe")
                else:
                    print("El precio debe ser un número entero positivo.")
            except ValueError:
                print("Debe ingresar un valor entero válido para el precio.")
                
            # Preguntar si desea continuar editando precios
            while True:
                resp = inputLindsay = input("¿Desea actualizar otro precio (s/n)?: ").strip().lower()
                if resp == "s":
                    break
                elif resp == "n":
                    procesar_actualizacion = False
                    break
                    
    elif opcion == "4":
        # Solicitud de datos al usuario
        c = input("Ingrese código de la prenda: ")
        nom = input("Ingrese nombre: ")
        cat = input("Ingrese categoría: ")
        tal = input("Ingrese talla: ")
        col = input("Ingrese color: ")
        mat = input("Ingrese material: ")
        uni = input("¿Es unisex? (s/n): ")
        
        # El precio y las unidades requieren capturarse con try-except para evitar caídas
        try:
            pre = int(input("Ingrese precio: "))
        except ValueError:
            pre = -1 # Forzamos un valor incorrecto para que falle la validación limpiamente
            
        try:
            unid = int(input("Ingrese unidades: "))
        except ValueError:
            unid = -1
            
        # Llamado a las funciones de validación independientes
        v_c = validar_codigo(c)
        v_nom = validar_nombre(nom)
        v_cat = validar_categoria(cat)
        v_tal = validar_talla(tal)
        v_col = validar_color(col)
        v_mat = validar_material(mat)
        v_uni = validar_es_unisex(uni)
        v_pre = validar_precio(pre)
        v_unid = validar_unidades(unid)
        
        # Validamos en cascada o en conjunto en el programa principal
        if not v_c:
            print("Error: El código no puede estar vacío o ya existe en el sistema.")
        elif not v_nom:
            print("Error: El nombre no puede estar vacío.")
        elif not v_cat:
            print("Error: La categoría no puede estar vacía.")
        elif not v_tal:
            print("Error: La talla no puede estar vacía.")
        elif not v_col:
            print("Error: El color no puede estar vacío.")
        elif not v_mat:
            print("Error: El material no puede estar vacío.")
        elif not v_uni:
            print("Error: En 'es_unisex' debe ingresar 's' o 'n'.")
        elif not v_pre:
            print("Error: El precio debe ser un número entero mayor que cero.")
        elif not v_unid:
            print("Error: Las unidades deben ser un número entero mayor o igual a cero.")
        else:
            # Si pasa todas las validaciones, convertimos a booleano el campo unisex
            booleano_unisex = True if uni.strip().lower() == 's' else False
            
            # Guardamos llamando a la función obligatoria
            resultado_agregar = agregar_prenda(c, nom, cat, tal, col, mat, booleano_unisex, pre, unid)
            if resultado_agregar:
                print("Prenda agregada")
            else:
                print("El código ya existe")
                
    elif opcion == "5":
        cod_eliminar = input("Ingrese código de la prenda a eliminar: ")
        if eliminar_prenda(cod_eliminar):
            print("Prenda eliminada")
        else:
            print("El código no existe")
            
    elif opcion == "6":
        print("Programa finalizado.")
        activo = False
        
    else:
        print("Debe seleccionar una opción válida")

if __name__ == "__main__":
    ejecutar_sistema()        