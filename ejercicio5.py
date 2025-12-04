subtotal = float(input("ingrese el valor: "))
iva = float(input("ingrese el valor del iva: "))

def calcular_total(subtotal,iva):
    total = subtotal + iva
    return total

total = calcular_total(subtotal, iva)

print(f"El total a pagar es: ${total:.2f}")