# Evaluación Final POA - Problema 3: Reabastecimiento de inventario
# Tienda de artículos para mascotas
# Lenguaje: Python
# Paradigma: estructurado
#
# Objetivo:
# Calcular la cantidad de unidades que debe solicitarse para cada artículo
# cuando su stock actual sea menor que el stock mínimo requerido.
#
# Entrada:
# Una matriz donde cada fila contiene:
# [código del artículo, nombre, stock actual, stock mínimo]
#
# Reglas:
# - Si el stock actual es menor que el mínimo, se solicita la diferencia.
# - Si el stock actual es igual o mayor que el mínimo, no se solicita nada.
# - Al finalizar se muestra el total general de unidades a solicitar.
#
# Ejecución:
# Desde una terminal, ejecutar:
# py "Final POA - Problema 3-Reabastecimiento de inventario"


def calcular_cantidad_a_pedir(stock_actual: int, stock_minimo: int) -> int:
    """
    Calcula la cantidad exacta que debe solicitarse.

    Parametros:
        stock_actual: unidades disponibles actualmente.
        stock_minimo: unidades mínimas necesarias.

    Retorna:
        La diferencia entre el stock mínimo y el stock actual.
        Retorna 0 cuando el stock actual es suficiente.
    """
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0


def generar_reporte_reabastecimiento(inventario: list) -> None:
    """
    Recorre la matriz de inventario, calcula el reabastecimiento de cada artículo
    y muestra el reporte en consola.
    """
    print("=" * 60)
    print("REPORTE DE REABASTECIMIENTO - TIENDA DE MASCOTAS")
    print("=" * 60)

    total_unidades_pedir = 0

    for articulo in inventario:
        codigo = articulo[0]
        nombre = articulo[1]
        stock_actual = articulo[2]
        stock_minimo = articulo[3]

        cantidad_pedir = calcular_cantidad_a_pedir(stock_actual, stock_minimo)
        total_unidades_pedir += cantidad_pedir

        print(f"Artículo: {nombre} ({codigo}) | Cantidad a pedir: {cantidad_pedir}")

    print("-" * 60)
    print(f"Total general de unidades a solicitar: {total_unidades_pedir}")
    print("=" * 60)


def main() -> None:
    # Matriz con al menos 5 artículos:
    # [Código del artículo, Nombre del artículo, Stock actual, Stock mínimo requerido]
    matriz_inventario = [
        ["PROD-1", "Concentrado para perro adulto 15kg", 3, 8],
        ["PROD-2", "Arena sanitaria aglutinante 10kg", 14, 10],
        ["PROD-3", "Juguete mordedor de caucho", 0, 6],
        ["PROD-4", "Correa retráctil resistente", 9, 9],
        ["PROD-5", "Snack dental para mascotas", 2, 10],
        ["PROD-6", "Plato comedero antideslizante", 7, 5],
    ]

    generar_reporte_reabastecimiento(matriz_inventario)


if __name__ == "__main__":
    main()