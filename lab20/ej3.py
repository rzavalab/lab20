while True:
    try:
        n = int(input("Ingrese N (>=3): "))
        if n >= 3:
            break
        else:
            print("Error: N debe ser mayor o igual a 3.")
    except ValueError:
        print("Error: Debe ingresar un número entero.")

matriz = [[0] * n for _ in range(n)]
inicio_fila = 0
fin_fila = n - 1
inicio_col = 0
fin_col = n - 1
num = 1
while num <= n * n:

    for j in range(inicio_col, fin_col + 1):
        matriz[inicio_fila][j] = num
        num += 1
    inicio_fila += 1

    for i in range(inicio_fila, fin_fila + 1):
        matriz[i][fin_col] = num
        num += 1
    fin_col -= 1

    for j in range(fin_col, inicio_col - 1, -1):
        matriz[fin_fila][j] = num
        num += 1
    fin_fila -= 1

    for i in range(fin_fila, inicio_fila - 1, -1):
        matriz[i][inicio_col] = num
        num += 1
    inicio_col += 1

for fila in matriz:
    for valor in fila:
        print(f"{valor:4}", end="")
    print()
