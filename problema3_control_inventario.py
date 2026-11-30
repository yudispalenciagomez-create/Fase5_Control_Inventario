# Fase 5 - Evaluación Final POA
# Problema 3: Control de inventario

# Matriz de inventario:
# [Código, Nombre, Stock actual, Stock mínimo requerido]

inventario = [
    ["A001", "Mouse", 8, 15],
    ["A002", "Teclado", 20, 10],
    ["A003", "Monitor", 4, 8],
    ["A004", "Cable HDMI", 12, 12],
    ["A005", "Disco SSD", 3, 10]
]


def calcular_cantidad_pedir(stock_actual, stock_minimo):
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0


def mostrar_reabastecimiento(matriz_inventario):
    print("==============================================")
    print("       INFORME DE REABASTECIMIENTO")
    print("==============================================")

    for articulo in matriz_inventario:
        codigo = articulo[0]
        nombre = articulo[1]
        stock_actual = articulo[2]
        stock_minimo = articulo[3]

        cantidad = calcular_cantidad_pedir(
            stock_actual, stock_minimo
        )

        print(f"Artículo: {nombre}")
        print(f"Código: {codigo}")
        print(f"Stock actual: {stock_actual}")
        print(f"Cantidad a pedir: {cantidad}")
        print("----------------------------------------------")


# Ejecución principal
mostrar_reabastecimiento(inventario)