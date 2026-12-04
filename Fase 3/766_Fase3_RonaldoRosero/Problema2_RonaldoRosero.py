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

def control_cuotas():
    print("="*60)
    print("   CONTROL DE PAGOS CONJUNTO RESIDENCIAL   ".center(60))
    print("="*60)
    
    # Solicitar datos básicos con validación
    while True:
        try:
            num_residentes = int(input("Ingrese la cantidad de residentes: "))
            if num_residentes > 0:
                break
            else:
                print("Error: La cantidad debe ser mayor a 0.")
        except ValueError:
            print("Error: Ingrese un número entero válido.")

    while True:
        try:
            valor_cuota = float(input("Ingrese el valor de la cuota mensual: $"))
            if valor_cuota > 0:
                break
            else:
                print("Error: El valor debe ser mayor a 0.")
        except ValueError:
            print("Error: Ingrese un valor numérico válido.")

    al_dia = 0
    morosos = 0

    print("\n--- REGISTRO DE PAGOS ---")
    # Iterar sobre cada vecino
    for i in range(1, num_residentes + 1):
        print(f"\nVecino {i}:")
        pago = input("¿Ya pagó la cuota? (1: Sí, 0: No): ")
        
        while pago not in ['1', '0']:
            pago = input("Opción no válida. Ingrese 1 para Sí o 0 para No: ")
            
        if pago == '1':
            al_dia += 1
            print("-> Registrado como: Al día")
        else:
            morosos += 1
            print("-> Registrado como: Moroso")

    # CÁLCULO EXACTO SEGÚN EL ENUNCIADO
    total_adeudado = morosos * valor_cuota
    
    # --- IMPRESIÓN EN FORMATO DE TABLA PERFECTAMENTE ALINEADA ---
    print("\n" + "="*60)
    print("RESUMEN DE PAGOS".center(60))
    print("="*60)
    
    # Encabezados de la tabla (Total: 60 caracteres)
    print(f"| {'Descripción':<34} | {'Resultado':^19} |")
    print("-" * 60)
    
    # Filas con los datos exactos solicitados
    print(f"| {'Cantidad de vecinos al día':<34} | {al_dia:^19} |")
    print(f"| {'Cantidad de vecinos morosos':<34} | {morosos:^19} |")
    print("-" * 60)
    
    # Fila con el valor total adeudado
    print(f"| {'Valor total adeudado':<34} | {f'${total_adeudado:,.2f}':^19} |")
    print("="*60)

# Ejecutar el programa
if __name__ == "__main__":
    control_cuotas()