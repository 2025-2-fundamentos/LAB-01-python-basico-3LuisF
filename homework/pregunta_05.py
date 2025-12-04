"""
Escriba el codigo que ejecute la accion solicitada en cada pregunta. Los
datos requeridos se encuentran en el archivo data.csv. En este laboratorio
solo puede utilizar las funciones y librerias basicas de python. No puede
utilizar pandas, numpy o scipy.
"""


def pregunta_05():
    """
    Retorne una lista de tuplas con el valor maximo y minimo de la columna 2
    por cada letra de la columa 1.

    Rta/
    [('A', 9, 2), ('B', 9, 1), ('C', 9, 0), ('D', 8, 3), ('E', 9, 1)]

    """
    valores_por_letra = {}
    with open("./files/input/data.csv", "r") as file:

        for line in file:

            parts = line.strip().split("\t")
            letra = parts[0]
            valor = int(parts[1])

            if letra in valores_por_letra:
                max_actual, min_actual = valores_por_letra[letra]
                valores_por_letra[letra] = (max(max_actual, valor), min(min_actual, valor))
            else:
                valores_por_letra[letra] = (valor, valor)

    resultado = sorted((letra, max_valor, min_valor) for letra, (max_valor, min_valor) in valores_por_letra.items())
    return resultado
print(pregunta_05())
