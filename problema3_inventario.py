# Curso: Fundamentos de Programación (213022)
# Fase 5 - Evaluación Final POA
# Estudiante: Luis Emilio Gomez Aros
# Problema 3: Control y reabastecimiento de inventario

def calcular_cantidad_pedir(stock_actual, stock_minimo):
    """
    Determina la cantidad exacta a solicitar de un artículo.
    Si el stock actual es menor al mínimo, calcula la diferencia.
    De lo contrario, retorna 0.
    """
    if stock_actual < stock_minimo:
        cantidad = stock_minimo - stock_actual
    else:
        cantidad = 0
    return cantidad

def main():
    # Matriz inicial con formato: [Código, Nombre, Stock actual, Stock mínimo requerido]
    inventario = [
        ["ART-001", "Filtro de aceite", 4, 10],
        ["ART-002", "Bujía de encendido", 25, 20],
        ["ART-003", "Pastillas de freno", 3, 8],
        ["ART-004", "Lubricante sintético 1L", 12, 12],
        ["ART-005", "Batería 12V", 2, 5],
    ]

    print("==========================================================")
    print("         REPORTE DE REABASTECIMIENTO DE INVENTARIO        ")
    print("==========================================================")
    print(f"{'ARTÍCULO':<28} | {'CANTIDAD A PEDIR':<18}")
    print("----------------------------------------------------------")

    # Estructura repetitiva para recorrer cada fila de la matriz
    for articulo in inventario:
        codigo = articulo[0]
        nombre = articulo[1]
        stock_actual = articulo[2]
        stock_minimo = articulo[3]

        # Llamado a la función que aplica la lógica de negocio
        a_pedir = calcular_cantidad_pedir(stock_actual, stock_minimo)

        # Salida solicitada: nombre del artículo y cantidad exacta a solicitar
        print(f"{nombre:<28} | {a_pedir} unidades")

    print("==========================================================")

if __name__ == "__main__":
    main()

