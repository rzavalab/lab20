inicio = True
suma = 0
while True:
    suma = 0
    descuento1 = 0
    descuento2 = 0
    descuento3 = 0
    ingresomes = int(input("ingrese su saldo menusal : "))
    for i in range(0, 14):
        suma = suma + ingresomes
        if suma < 20000:
            pass 
        elif suma < 50000:
            descuento1 += ingresomes * 0.10
        elif suma < 100000:
            descuento2 += ingresomes * 0.20
        else:
            descuento3 += ingresomes * 0.30
    print("impuestos por tramo: \n [0 – 20000] → 0 \n<20000 – 50000]", descuento1, "\n<50000 – 100000] → ",descuento2, "\n<100000 - infinito → ", descuento3)
