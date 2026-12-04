# ==============================================================================
# Nombre del estudiante: Ronaldo Stiven Rosero Gutierrez
# Grupo: 213022_766
# Programa: Ingeniería de Sistemas
# Código Fuente: autoría propia (Ronaldo Rosero)
# ==============================================================================
# ==============================================================================
# Problema 10: Se requiere analizar la productividad de 4 empleados 
# durante 3 días, utilizando matrices. 
#  - Matriz A: cantidad de tareas completadas (enteros > 0). 
#  - Matriz B: tiempo promedio por tarea en minutos (enteros > 0). 
# Construir la matriz C, donde: Cij = Aij × Bij
# El programa debe mostrar: 
#  - Matriz C completa. 
#  - Empleado que acumuló mayor tiempo total. 
#  - Día con mayor tiempo total de trabajo considerando todos los empleados.
# ==============================================================================

def matriz_productividad():
    # Título principal
    print("="*75)
    print("ANÁLISIS DE PRODUCTIVIDAD (4 Empleados, 3 Días)".center(75))
    print("="*75)
    
    # Inicializar matrices
    matriz_a = []
    matriz_b = []
    
    # ---------------------------------------------------------
    # INGRESO DE DATOS
    # ---------------------------------------------------------
    print("\n--- INGRESO DE DATOS ---")
    
    print("\n>> MATRIZ A: Cantidad de tareas completadas")
    for i in range(4): 
        fila_a = []
        for j in range(3): 
            while True:
                try:
                    val = int(input(f"Empleado {i+1}, Día {j+1} (Tareas): "))
                    if val > 0:
                        fila_a.append(val)
                        break
                    else:
                        print("  [Error] Debe ser un entero mayor a 0.")
                except ValueError:
                    print("  [Error] Ingrese un número entero válido.")
        matriz_a.append(fila_a)
        print(f"   [Guardado] Empleado {i+1}: {fila_a}\n")
        
    print("\n>> MATRIZ B: Tiempo promedio por tarea (minutos)")
    for i in range(4):
        fila_b = []
        for j in range(3):
            while True:
                try:
                    val = int(input(f"Empleado {i+1}, Día {j+1} (Minutos): "))
                    if val > 0:
                        fila_b.append(val)
                        break
                    else:
                        print("  [Error] Debe ser un entero mayor a 0.")
                except ValueError:
                    print("  [Error] Ingrese un número entero válido.")
        matriz_b.append(fila_b)
        print(f"   [Guardado] Empleado {i+1}: {fila_b}\n")

    # Construir Matriz C
    matriz_c = []
    for i in range(4):
        fila_c = []
        for j in range(3):
            fila_c.append(matriz_a[i][j] * matriz_b[i][j])
        matriz_c.append(fila_c)

    # --- CÁLCULOS ---
    # 1. Totales por empleado
    tiempos_empleados = [sum(fila) for fila in matriz_c]
    max_tiempo_emp = max(tiempos_empleados)
    empleados_max = [i + 1 for i, tiempo in enumerate(tiempos_empleados) if tiempo == max_tiempo_emp]
    
    # 2. Totales por día
    tiempos_dias = [0, 0, 0]
    for i in range(4):
        for j in range(3):
            tiempos_dias[j] += matriz_c[i][j]
            
    max_tiempo_dia = max(tiempos_dias)
    dias_max = [i + 1 for i, tiempo in enumerate(tiempos_dias) if tiempo == max_tiempo_dia]

    # ---------------------------------------------------------
    # IMPRESIÓN DE RESULTADOS EN TABLAS
    # ---------------------------------------------------------
    
    # TABLA 1: Matriz A
    print("\n" + "="*75)
    print("1. MATRIZ A (Tareas completadas)".center(75))
    print("="*75)
    print(f"| {'Empleado':^15} | {'Día 1':^16} | {'Día 2':^16} | {'Día 3':^16} |")
    print("-" * 75)
    for i in range(4):
        print(f"| {f'Empleado {i+1}':^15} | {matriz_a[i][0]:^16} | {matriz_a[i][1]:^16} | {matriz_a[i][2]:^16} |")
    print("="*75)

    # TABLA 2: Matriz B
    print("\n" + "="*75)
    print("2. MATRIZ B (Tiempo promedio por tarea en min)".center(75))
    print("="*75)
    print(f"| {'Empleado':^15} | {'Día 1':^16} | {'Día 2':^16} | {'Día 3':^16} |")
    print("-" * 75)
    for i in range(4):
        print(f"| {f'Empleado {i+1}':^15} | {matriz_b[i][0]:^16} | {matriz_b[i][1]:^16} | {matriz_b[i][2]:^16} |")
    print("="*75)

    # TABLA 3: Matriz C Completa
    print("\n" + "="*75)
    print("3. MATRIZ C COMPLETA (Tiempo Total = A x B)".center(75))
    print("="*75)
    print(f"| {'Empleado':^15} | {'Día 1 (min)':^16} | {'Día 2 (min)':^16} | {'Día 3 (min)':^16} |")
    print("-" * 75)
    for i in range(4):
        print(f"| {f'Empleado {i+1}':^15} | {matriz_c[i][0]:^16} | {matriz_c[i][1]:^16} | {matriz_c[i][2]:^16} |")
    print("="*75)
            
    # TABLA 4: Conclusiones del Análisis
    print("\n" + "="*75)
    print("4. RESULTADOS DEL ANÁLISIS".center(75))
    print("="*75)
    print(f"| {'Métrica Evaluada':<36} | {'Resultado Obtenido':^34} |")
    print("-" * 75)
    
    # Formatear texto del Empleado
    if len(empleados_max) == 1:
        res_empleado = f"Empleado {empleados_max[0]} con {max_tiempo_emp} min"
    elif len(empleados_max) == 2:
        res_empleado = f"Empleados {empleados_max[0]} y {empleados_max[1]} con {max_tiempo_emp} min"
    else:
        str_emps = ", ".join(str(e) for e in empleados_max[:-1])
        res_empleado = f"Empleados {str_emps} y {empleados_max[-1]} con {max_tiempo_emp} min"
        
    # Formatear texto del Día
    if len(dias_max) == 1:
        res_dia = f"Día {dias_max[0]} con {max_tiempo_dia} min"
    elif len(dias_max) == 2:
        res_dia = f"Días {dias_max[0]} y {dias_max[1]} con {max_tiempo_dia} min"
    else:
        str_dias = ", ".join(str(d) for d in dias_max[:-1])
        res_dia = f"Días {str_dias} y {dias_max[-1]} con {max_tiempo_dia} min"

    print(f"| {'Empleado con mayor tiempo total':<36} | {res_empleado:^34} |")
    print(f"| {'Día con mayor tiempo de trabajo':<36} | {res_dia:^34} |")
    print("="*75)

# Ejecutar el programa
if __name__ == "__main__":
    matriz_productividad()