valor_inicial = float(input("ingrese el valor: "))

def calcular_iva(valor_inicial):
    iva = valor_inicial * 0.19
    return iva

valor_iva = calcular_iva(valor_inicial)
total = valor_inicial + valor_iva
print ("el valor del iva es: ",valor_iva)
print("el precio final es: ",total)