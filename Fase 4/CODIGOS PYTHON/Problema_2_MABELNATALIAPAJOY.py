# ==========================================
# CURSO: Fundamentos de Programación - UNAD
# FASE 4: Componente Práctico
# PROBLEMA SELECCIONADO: Problema 2 ("Gestión de ventas y bonos")
# ROL ASUMIDO: Responsable de pruebas
# ==========================================

# Diccionario inicial con las ventas de los primeros meses
VENTAS_POR_MES = {"enero": 1500, "febrero": 2200, "marzo": 1800}
LIMITE_BONO = 5000

def solicitar_datos():
    """
    Función encargada de solicitar el nombre del vendedor 
    y capturar de forma segura el valor de las ventas de abril.
    Incluye un bloque try-except para evitar que letras rompan el programa.
    """
    nombre_vendedor = input("Ingrese su nombre: ")

    try:
        cantidad_nueva = int(input("Ingrese las ventas de abril: "))
    except ValueError:
        print("Entrada inválida, usando 0.")
        cantidad_nueva = 0

    return nombre_vendedor, cantidad_nueva

def agregar_ventas(datos_actuales, mes, monto):
    """
    Función que agrega el nuevo mes de ventas al diccionario
    y retorna una lista con todos los valores acumulados.
    """
    datos_actuales[mes] = monto
    return list(datos_actuales.values())

def revisar_bono(ventas_totales, limite):
    """
    Función lógica que evalúa si las ventas totales superan 
    el límite establecido para otorgar el bono.
    """
    if ventas_totales > limite:
        monto_bono = ventas_totales / limite
        print(f"¡Felicidades! Gana un bono. Total de ventas: {ventas_totales}")
    else:
        print(f"Siga esforzándose para el bono. Total de ventas: {ventas_totales}")

# Ciclo principal de ejecución
contador = 1
while contador < 3:
    print(f"\n--- Iteración {contador} ---")

    vendedor, nuevas_ventas = solicitar_datos()

    # Copiamos o actualizamos el diccionario de forma segura
    VENTAS_POR_MES_NUEVO = agregar_ventas(VENTAS_POR_MES, "abril", nuevas_ventas)

    total_anual = sum(VENTAS_POR_MES_NUEVO)

    try:
        # Se corrige el error del nombre de la variable usando LIMITE_BONO
        revisar_bono(total_anual, LIMITE_BONO)
        print(f"Ventas registradas correctamente para el vendedor: {vendedor}")
    except Exception as e:
        print("Ocurrió un problema en el cálculo final.")
        
    contador += 1
