# ==========================================
# FUNCIONES DE MENÚ Y BÚSQUEDA GENERAL
# ==========================================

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

def buscar_codigo(codigo, diccionario):
    # Validamos sin distinguir mayúsculas/minúsculas
    for key in diccionario.keys():
        if key.upper() == codigo.upper():
            return True
    return False

def obtener_clave_exacta(codigo, diccionario):
    # Función auxiliar para obtener la clave original respetando su formato
    for key in diccionario.keys():
        if key.upper() == codigo.upper():
            return key
    return None


# ==========================================
# FUNCIONES DE LAS OPCIONES DEL MENÚ
# ==========================================

# Opción 1
def cupos_tipo(tipo, planes, inscripciones):
    tipo_buscado = tipo.lower()
    total_cupos = 0
    for cod, datos in planes.items():
        if datos[1].lower() == tipo_buscado:
            total_cupos += inscripciones[cod][1]
    print(f"El total de cupos disponibles es: {total_cupos}")

# Opción 2
def busqueda_precio(p_min, p_max, planes, inscripciones):
    encontrados = []
    for cod, datos in inscripciones.items():
        precio = datos[0]
        cupos = datos[1]
        
        if p_min <= precio <= p_max and cupos > 0:
            nombre_plan = planes[cod][0]
            encontrados.append(f"{nombre_plan}--{cod}")
            
    if encontrados:
        encontrados.sort() # Orden alfabético
        print(f"Los planes encontrados son: {encontrados}")
    else:
        print("No hay planes en ese rango de precios.")

# Opción 3
def actualizar_precio(codigo, nuevo_precio, inscripciones):
    if buscar_codigo(codigo, inscripciones):
        clave_real = obtener_clave_exacta(codigo, inscripciones)
        inscripciones[clave_real][0] = nuevo_precio
        return True
    return False

# ==========================================
# FUNCIONES DE VALIDACIÓN (Opción 4)
# ==========================================
def val_codigo(codigo, planes):
    if not codigo or codigo.isspace():
        return False
    if buscar_codigo(codigo, planes):
        return False
    return True

def val_nombre(nombre):
    return bool(nombre and not nombre.isspace())

def val_tipo(tipo):
    return tipo.lower() in ['mensual', 'trimestral', 'anual']

def val_duracion(duracion):
    return duracion > 0

def val_s_n(respuesta):
    return respuesta.lower() in ['s', 'n']

def val_horario(horario):
    return bool(horario and not horario.isspace())

def val_precio(precio):
    return precio > 0

def val_cupos(cupos):
    return cupos >= 0

def agregar_plan(codigo, nombre, tipo, duracion, acceso_piscina, incluye_clases, horario, precio, cupos, planes, inscripciones):
    # Si el código existe, retorna False según requerimiento
    if buscar_codigo(codigo, planes):
        return False
        
    codigo = codigo.upper() # Estandarizamos la clave a mayúscula
    planes[codigo] = [nombre, tipo.lower(), duracion, acceso_piscina, incluye_clases, horario]
    inscripciones[codigo] = [precio, cupos]
    return True

# ==========================================
# FUNCIÓN DE ELIMINACIÓN (Opción 5)
# ==========================================
def eliminar_plan(codigo, planes, inscripciones):
    if buscar_codigo(codigo, planes):
        clave_real = obtener_clave_exacta(codigo, planes)
        del planes[clave_real]
        del inscripciones[clave_real]
        return True
    return False

# ==========================================
# PROGRAMA PRINCIPAL
# ==========================================
def main():
    # Inicialización de diccionarios
    planes = {
        'F001': ['Plan Básico', 'mensual', 1, False, False, 'libre'],
        'F002': ['Plan Full', 'mensual', 1, True, True, 'libre'],
        'F003': ['Plan Estudiante', 'trimestral', 3, False, True, 'tarde'],
        'F004': ['Plan Senior', 'trimestral', 3, True, False, 'mañana'],
        'F005': ['Plan Anual Pro', 'anual', 12, True, True, 'libre'],
        'F006': ['Plan Nocturno', 'mensual', 1, False, True, 'noche']
    }
    
    inscripciones = {
        'F001': [14990, 30],
        'F002': [22990, 10],
        'F003': [39990, 0],
        'F004': [35990, 6],
        'F005': [159990, 2],
        'F006': [18990, 15]
    }

    while True:
        print("\n========== MENÚ PRINCIPAL ==========")
        print("1. Cupos por tipo de plan")
        print("2. Búsqueda de planes por rango de precio")
        print("3. Actualizar precio de plan")
        print("4. Agregar plan")
        print("5. Eliminar plan")
        print("6. Salir")
        print("=====================================")
        
        opcion = leer_opcion()

        if opcion == 1:
            tipo = input("Ingrese tipo de plan a consultar: ")
            cupos_tipo(tipo, planes, inscripciones)

        elif opcion == 2:
            while True:
                try:
                    p_min = int(input("Ingrese precio mínimo: "))
                    p_max = int(input("Ingrese precio máximo: "))
                    if p_min >= 0 and p_min <= p_max:
                        busqueda_precio(p_min, p_max, planes, inscripciones)
                        break
                    else:
                        print("El precio mínimo debe ser mayor a 0 y menor o igual al máximo.")
                except ValueError:
                    print("Debe ingresar valores enteros")

        elif opcion == 3:
            while True:
                codigo = input("Ingrese código del plan: ")
                try:
                    nuevo_precio = int(input("Ingrese nuevo precio: "))
                    if nuevo_precio > 0:
                        exito = actualizar_precio(codigo, nuevo_precio, inscripciones)
                        if exito:
                            print("Precio actualizado")
                        else:
                            print("El código no existe")
                        
                        continuar = input("¿Desea actualizar otro precio (s/n)?: ").lower()
                        if continuar == 'n':
                            break
                    else:
                        print("El precio debe ser un entero positivo.")
                except ValueError:
                    print("Debe ingresar valores enteros")

        elif opcion == 4:
            cod = input("Ingrese código del plan: ")
            if not val_codigo(cod, planes):
                print("Error: El código está vacío o ya existe.")
                continue
                
            nombre = input("Ingrese nombre del plan: ")
            if not val_nombre(nombre):
                print("Error: El nombre no puede estar vacío.")
                continue

            tipo = input("Ingrese tipo (mensual/trimestral/anual): ")
            if not val_tipo(tipo):
                print("Error: El tipo debe ser exactamente 'mensual', 'trimestral' o 'anual'.")
                continue

            try:
                duracion = int(input("Ingrese duración (meses): "))
                if not val_duracion(duracion):
                    print("Error: La duración debe ser mayor que cero.")
                    continue
            except ValueError:
                print("Error: La duración debe ser un número.")
                continue

            piscina_str = input("¿Incluye acceso a piscina? (s/n): ")
            if not val_s_n(piscina_str):
                print("Error: Debe ingresar 's' o 'n'.")
                continue
            acceso_piscina = True if piscina_str.lower() == 's' else False

            clases_str = input("¿Incluye clases grupales? (s/n): ")
            if not val_s_n(clases_str):
                print("Error: Debe ingresar 's' o 'n'.")
                continue
            incluye_clases = True if clases_str.lower() == 's' else False

            horario = input("Ingrese horario: ")
            if not val_horario(horario):
                print("Error: El horario no puede estar vacío.")
                continue

            try:
                precio = int(input("Ingrese precio: "))
                if not val_precio(precio):
                    print("Error: El precio debe ser mayor que cero.")
                    continue
            except ValueError:
                print("Error: El precio debe ser un número.")
                continue

            try:
                cupos = int(input("Ingrese cupos: "))
                if not val_cupos(cupos):
                    print("Error: Los cupos deben ser mayor o igual a cero.")
                    continue
            except ValueError:
                print("Error: Los cupos deben ser un número.")
                continue
            
            # Si todas las validaciones pasan
            exito = agregar_plan(cod, nombre, tipo, duracion, acceso_piscina, incluye_clases, horario, precio, cupos, planes, inscripciones)
            if exito:
                print("Plan agregado")
            else:
                print("El código ya existe")

        elif opcion == 5:
            codigo = input("Ingrese código del plan a eliminar: ")
            exito = eliminar_plan(codigo, planes, inscripciones)
            if exito:
                print("Plan eliminado")
            else:
                print("El código no existe")

        elif opcion == 6:
            print("Programa finalizado.")
            break

# Punto de entrada del programa
if __name__ == "__main__":
    main()