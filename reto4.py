costo_unitario = float(input("ingrese el valor unitario: "))
precio_venta = float(input("ingrese el valor a la hora de vender: "))

def total_venta(costo_unitario,precio_venta):
    total = costo_unitario - precio_venta
    return total
total = total_venta(costo_unitario,precio_venta)
print(f"las ganancias son: ${total:.2f}")