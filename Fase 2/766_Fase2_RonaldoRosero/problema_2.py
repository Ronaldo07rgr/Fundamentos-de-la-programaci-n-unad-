# ==============================================================================
# Nombre del estudiante: Ronaldo Stiven Rosero Gutierrez
# Grupo: 213022_766
# Programa: Ingeniería de Sistemas
# Código Fuente: autoría propia (Ronaldo Rosero)
# ==============================================================================
# ==============================================================================
# Problema 2: En un conjunto residencial, cada vecino debe pagar una 
# cuota mensual para mantenimiento. El administrador desea un 
# programa que revise el estado de pago de todos los vecinos. 
# El programa debe: 
#  - Solicitar la cantidad de residentes del conjunto. 
#  - Solicitar el valor de la cuota mensual. 
#  - Para cada vecino:  
#    o Preguntar si ya pagó la cuota. 
#    o Registrar al vecino como “al día” o “moroso”. 
#  - El proceso se repite hasta revisar todos los vecinos. 
# Al finalizar, el programa debe mostrar: 
#  - Cantidad de vecinos al día. 
#  - Cantidad de vecinos morosos. 
#  - Valor total adeudado, calculado como: 
#    número de vecinos morosos × valor de la cuota
# ==============================================================================

# 1. Definición de constantes (pesos en gramos)
PESO_PAYASO: int = 112
PESO_MUNECA: int = 75



# 2. Función que calcula el peso total del pedido
def calcular_peso(payasos: int, munecas: int) -> int:
    """
    Calcula el peso total del pedido en gramos.

    Parámetros:
        payasos (int): cantidad de payasos de tela
        munecas (int): cantidad de muñecas clásicas

    Retorna:
        int: peso total en gramos
    """
    PESO_PAYASOS: int = payasos * PESO_PAYASO
    PESO_MUNECAS: int = munecas * PESO_MUNECA
    PESO_TOTAL: int = PESO_PAYASOS + PESO_MUNECAS
    return PESO_TOTAL

    # 3. Entradas: solicitar la cantidad de productos
print("---SISTEMA DE ENVÍOS 'MUNDO MÁGICO'---")
CANTIDAD_PAYASOS: int = int(input("Ingrese la cantidad de payasos de tela: "))
CANTIDAD_MUNECAS: int = int(input("Ingrese la cantidad de muñecas clásicas: "))

    # 4. Proceso: llamar a la función para calcular el peso total
PESO_TOTAL: int = calcular_peso(CANTIDAD_PAYASOS, CANTIDAD_MUNECAS)

    # 5. Salida: mostrar el resultado
print("\n-------------------------------------------------")
print("               RESUMEN DEL PEDIDO                 ")
print("--------------------------------------------------")
print(f"• Payasos  ({CANTIDAD_PAYASOS} uni) : {CANTIDAD_PAYASOS * PESO_PAYASO:>10} g")
print(f"• Muñecas  ({CANTIDAD_MUNECAS} uni) : {CANTIDAD_MUNECAS * PESO_MUNECA:>10} g")
print("--------------------------------------------------")
print(f"PESO TOTAL EN GRAMOS : {PESO_TOTAL:>10} g")
print("==================================================")
