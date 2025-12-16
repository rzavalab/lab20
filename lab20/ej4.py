import math

def normalizar_minmax(lista):
    minimo = min(lista)
    maximo = max(lista)
    rango = maximo - minimo

    if rango == 0:
        raise ZeroDivisionError("No se puede aplicar minmax: max - min = 0")

    resultado = []
    for x in lista:
        resultado.append((x - minimo) / rango)

    return resultado

import math

def normalizar_zscore(lista):
    suma = 0
    for x in lista:
        suma += x
    media = suma / len(lista)

    suma_var = 0
    for x in lista:
        suma_var += (x - media) ** 2
    desviacion = math.sqrt(suma_var / len(lista))

    if desviacion == 0:
        raise ZeroDivisionError("No se puede aplicar zscore: desviación = 0")

    resultado = []
    for x in lista:
        resultado.append((x - media) / desviacion)

    return resultado

import math

def normalizar_unit(lista):
    suma_cuadrados = 0
    for x in lista:
        suma_cuadrados += x ** 2
    norma = math.sqrt(suma_cuadrados)

    if norma == 0:
        raise ZeroDivisionError("No se puede aplicar unit: norma = 0")

    resultado = []
    for x in lista:
        resultado.append(x / norma)

    return resultado

valores = [40, 50, 30]
print(normalizar_minmax(valores))
print(normalizar_zscore(valores))
print(normalizar_unit(valores))
print("Original:", valores)