# ============================================================
# Curso: Fundamentos de Programación - Código 213022
# Fase 5 - Evaluación Final POA
# Problema 2: Restaurante y promoción del menú
# Estudiante: Ronaldo Stiven Rosero Gutierrez
# Grupo: 766
# ============================================================

# Constantes del negocio
CATEGORIA_OBJETIVO = "Bebidas"
UMBRAL_PRECIO = 10000
DESCUENTO = 0.15  # 15 %

def calcular_precio_final(categoria, precio_base,
                          categoria_objetivo=CATEGORIA_OBJETIVO,
                          umbral=UMBRAL_PRECIO):
    """
    Calcula el precio final de un producto.
    Aplica 15 % de descuento si la categoría es la objetivo
    Y el precio base es MAYOR que el umbral.
    """
    if categoria == categoria_objetivo and precio_base > umbral:
        return round(precio_base * (1 - DESCUENTO))
    return precio_base

def formato_precio(valor):
    """Devuelve el precio con símbolo y separador de miles: $12,000."""
    return f"${valor:,.0f}"

def mostrar_menu_con_promocion(menu):
    """
    Recorre la matriz del menú y muestra para cada producto
    su nombre, precio base, precio final y si tuvo promoción.
    """
    ancho = 68
    print("=" * ancho)
    print("MENÚ CON PROMOCIÓN")
    print(f"Promoción: {DESCUENTO * 100:.0f}% en '{CATEGORIA_OBJETIVO}' "
          f"con precio base mayor a {formato_precio(UMBRAL_PRECIO)}")
    print("=" * ancho)
    print(f"{'Producto':<18}{'Categoría':<12}{'Base':>10}{'Final':>10}  Promoción")
    print("-" * ancho)

    for nombre, categoria, precio_base in menu:
        precio_final = calcular_precio_final(categoria, precio_base)
        promocion = "Sí (-15%)" if precio_final < precio_base else "No"

        print(f"{nombre:<18}{categoria:<12}"
              f"{formato_precio(precio_base):>10}"
              f"{formato_precio(precio_final):>10}  {promocion}")

    print("=" * ancho)

def main():
    # Matriz: [Nombre del producto, Categoría, Precio base]
    menu = [
        ["Café americano", "Bebidas", 8000],     # categoría objetivo, bajo el umbral
        ["Jugo natural", "Bebidas", 12000],      # cumple ambas condiciones
        ["Limonada", "Bebidas", 15000],          # cumple ambas condiciones
        ["Té frío", "Bebidas", 10000],           # justo en el umbral: NO aplica
        ["Hamburguesa", "Comidas", 25000],       # precio alto, otra categoría
        ["Pizza personal", "Comidas", 18000],
        ["Ensalada", "Entradas", 9000],
        ["Brownie", "Postres", 11000],
    ]

    mostrar_menu_con_promocion(menu)

if __name__ == "__main__":
    main()