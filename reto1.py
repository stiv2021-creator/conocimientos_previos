cliente_1 = float(input("ingrese el numero: "))
cliente_2 = float(input("ingrese el numero: "))
cliente_3 = float(input("ingrese el numero: "))

def calcular_datos(cliente_1,cliente_2,cliente_3):
    total = cliente_1 + cliente_2 + cliente_3
    return total
total = calcular_datos(cliente_1, cliente_2, cliente_3)
print ("la suma de los tres numeros es: ",total)